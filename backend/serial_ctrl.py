"""Send an AURA toolpath to the Arduino, one command at a time.

The toolpath stage produces G-code in wall millimetres (origin top-left, +y down).
The Arduino takes simpler commands in machine millimetres:

    MOVE X120.00 Y85.50     SPRAY ON     SPRAY OFF     HOME     STOP

and answers each with "ok" (or "error..."). This file translates and sends.

    python serial_ctrl.py FILE                 dry run: print, send nothing
    python serial_ctrl.py FILE --port COM3     send to the Arduino

FILE is a text file of G-code lines, or a saved /api/toolpath JSON reply.

The Arduino side is tools/aura_motion/aura_motion.ino. x_sync_jog.ino does
not understand these commands, and this program refuses to send to it.
"""
import argparse
import json
import math
import pathlib
import re
import sys
import time

from toolpath_generator import TRAVEL_X_MM, TRAVEL_Y_MM

BAUD = 115200
REPLY_TIMEOUT_S = 5.0
SLOWEST_MM_S = 10.0        # only used to decide how long to wait for a long move
TOLERANCE_MM = 0.5

_WORD = re.compile(r"([A-Z])\s*(-?\d+(?:\.\d+)?)")


class BridgeError(RuntimeError):
    """The program cannot be translated, or the Arduino did not cooperate."""


def translate(gcode, flip_x=False, flip_y=True, homing=False,
              travel_x=TRAVEL_X_MM, travel_y=TRAVEL_Y_MM):
    """G-code lines -> Arduino commands.

    The whole program is checked before anything is returned, so one bad line
    means nothing gets sent.

    flip_y  the wall's +y points down, the machine's points up.
    flip_x  turn on if the start marks are at the wall's RIGHT side.
    """
    commands = []
    spraying = False
    for number, raw in enumerate(gcode, 1):
        line = raw.split(";")[0].strip().upper()
        if not line:
            continue
        code, _, rest = line.partition(" ")
        rest = rest.strip()

        def fail(why):
            raise BridgeError(f"Line {number} ({raw.strip()!r}): {why}")

        if code in ("G0", "G00", "G1", "G01"):
            words = dict(_WORD.findall(rest))
            if _WORD.sub("", rest).strip() or set(words) - {"X", "Y", "F"}:
                fail("cannot read this move")
            if "X" not in words or "Y" not in words:
                fail("a move needs both X and Y")
            x, y = float(words["X"]), float(words["Y"])
            if flip_x:
                x = travel_x - x
            if flip_y:
                y = travel_y - y
            if not (-TOLERANCE_MM <= x <= travel_x + TOLERANCE_MM
                    and -TOLERANCE_MM <= y <= travel_y + TOLERANCE_MM):
                fail(f"outside the travel of {travel_x:g} x {travel_y:g} mm")
            x = min(max(x, 0.0), travel_x)
            y = min(max(y, 0.0), travel_y)
            commands.append(f"MOVE X{x:.2f} Y{y:.2f}")
        elif code in ("M3", "M03") and not rest:
            commands.append("SPRAY ON")
            spraying = True
        elif code in ("M5", "M05") and not rest:
            commands.append("SPRAY OFF")
            spraying = False
        elif code == "G28" and not rest:
            if not homing:
                fail("homing needs limit switches; none are fitted")
            commands.append("HOME")
        elif code in ("G21", "G90") and not rest:
            continue           # millimetres, absolute: already assumed
        else:
            fail("unknown command")
    if spraying:
        commands.append("SPRAY OFF")
    return commands


class Gantry:
    """Talks to the Arduino through anything with write() and readline()."""

    def __init__(self, port, log=print):
        self.port = port
        self.log = log

    def _wait_ok(self, timeout):
        deadline = time.monotonic() + timeout
        buffer = b""
        while time.monotonic() < deadline:
            buffer += self.port.readline()
            if not buffer.endswith(b"\n"):
                continue
            text = buffer.decode(errors="replace").strip()
            buffer = b""
            if text == "ok":
                return
            if text.lower().startswith("error"):
                raise BridgeError(f"Arduino answered: {text}")
            if text:
                self.log(f"  arduino: {text}")
        raise BridgeError(f"No 'ok' from the Arduino within {timeout:.0f} s")

    def _send(self, command, timeout):
        self.port.write((command + "\n").encode("ascii"))
        self._wait_ok(timeout)

    def make_safe(self):
        """Best effort: stop moving and close the spray."""
        for command in ("STOP", "SPRAY OFF"):
            try:
                self.port.write((command + "\n").encode("ascii"))
            except Exception:           # the cable may be what failed
                pass

    def run(self, commands):
        """Send the commands in order. Stops at the first problem.

        There is no automatic resend: if a late 'ok' arrived after a resend,
        every later 'ok' would be credited to the wrong command.
        """
        try:
            self._wait_ok(REPLY_TIMEOUT_S)          # the sketch says ok at boot
        except BridgeError as error:
            raise BridgeError(
                f"{error}. Is the motion sketch uploaded? "
                "x_sync_jog.ino does not answer this way.") from None
        x = y = 0.0                                 # where the plates start
        try:
            self._send("SPRAY OFF", REPLY_TIMEOUT_S)
            for index, command in enumerate(commands, 1):
                timeout = REPLY_TIMEOUT_S
                if command.startswith("MOVE"):
                    _, tx, ty = command.split()
                    tx, ty = float(tx[1:]), float(ty[1:])
                    timeout += math.hypot(tx - x, ty - y) / SLOWEST_MM_S
                    x, y = tx, ty
                elif command == "HOME":
                    timeout += (TRAVEL_X_MM + TRAVEL_Y_MM) / SLOWEST_MM_S
                    x = y = 0.0
                self.log(f"{index}/{len(commands)}  {command}")
                self._send(command, timeout)
        except BaseException:                       # includes Ctrl+C
            self.make_safe()
            raise


def load_gcode(path):
    text = pathlib.Path(path).read_text(encoding="utf-8-sig")
    if text.lstrip().startswith("{"):
        return json.loads(text)["gcode"]
    return text.splitlines()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("file", help="G-code text file or saved /api/toolpath JSON")
    parser.add_argument("--port", help="e.g. COM3. Without it nothing is sent")
    parser.add_argument("--flip-x", action="store_true",
                        help="start marks are on the wall's right side")
    parser.add_argument("--no-flip-y", action="store_true")
    parser.add_argument("--return", dest="go_back", action="store_true",
                        help="go back to the start when finished")
    parser.add_argument("--homing", action="store_true",
                        help="allow G28 (only with limit switches fitted)")
    args = parser.parse_args(argv)

    try:
        commands = translate(load_gcode(args.file), flip_x=args.flip_x,
                             flip_y=not args.no_flip_y, homing=args.homing)
    except (BridgeError, OSError, KeyError, ValueError) as error:
        print(f"Cannot use this file: {error}")
        return 1
    if args.go_back:
        commands += ["SPRAY OFF", "MOVE X0.00 Y0.00"]

    if not args.port:
        print("\n".join(commands))
        print(f"\nDry run: {len(commands)} commands, nothing sent.")
        return 0

    if input("Are the plates on the pencil marks? Type yes: ").strip().lower() != "yes":
        print("Nothing sent.")
        return 1
    import serial                  # pip install pyserial  (NOT "serial")
    try:
        with serial.Serial(args.port, BAUD, timeout=0.1, write_timeout=1) as port:
            Gantry(port).run(commands)
    except KeyboardInterrupt:
        print("\nStopped by you.")
        return 1
    except (BridgeError, serial.SerialException) as error:
        print(f"\nStopped: {error}")
        return 1
    print("Done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
