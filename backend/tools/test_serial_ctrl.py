"""Checks serial_ctrl.py against a fake Arduino. No hardware needed.

    python backend/tools/test_serial_ctrl.py
"""
import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import serial_ctrl as sc
from toolpath_generator import TRAVEL_X_MM, TRAVEL_Y_MM, events_to_gcode, generate_toolpath

sc.REPLY_TIMEOUT_S = 0.2          # keep the failure cases quick
sc.SLOWEST_MM_S = 1e6
failures = []


def check(label, condition):
    print(("PASS " if condition else "FAIL ") + label)
    if not condition:
        failures.append(label)


class FakeArduino:
    def __init__(self, banner=b"ok\r\n", fail_on=None, silent_on=None, interrupt_on=None):
        self.queue = [banner]
        self.received, self.spray_moves, self.dry_moves = [], [], []
        self.spraying = self.interrupt = False
        self.fail_on, self.silent_on, self.interrupt_on = fail_on, silent_on, interrupt_on

    def write(self, data):
        command = data.decode().strip()
        self.received.append(command)
        if command == self.interrupt_on:
            self.interrupt = True
            return
        if command == self.silent_on:
            return
        if command == self.fail_on:
            self.queue.append(b"error: test\r\n")
            return
        if command.startswith("SPRAY"):
            self.spraying = command == "SPRAY ON"
        elif command.startswith("MOVE"):
            (self.spray_moves if self.spraying else self.dry_moves).append(command)
        self.queue.append(b"ok\r\n")

    def readline(self):
        if self.interrupt:
            self.interrupt = False
            raise KeyboardInterrupt
        return self.queue.pop(0) if self.queue else b""


def run(commands, **kwargs):
    arduino = FakeArduino(**kwargs)
    try:
        sc.Gantry(arduino, log=lambda text: None).run(commands)
        return arduino, None
    except (sc.BridgeError, KeyboardInterrupt) as error:
        return arduino, error


def refused(lines, **kwargs):
    try:
        sc.translate(lines, **kwargs)
        return False
    except sc.BridgeError:
        return True


program = ["G0 X50 Y50", "M3", "G1 X300 Y50", "M5", "G0 X50 Y90"]
commands = sc.translate(program)
check("Y is flipped, spray translated",
      commands == [f"MOVE X50.00 Y{TRAVEL_Y_MM - 50:.2f}", "SPRAY ON",
                   f"MOVE X300.00 Y{TRAVEL_Y_MM - 50:.2f}", "SPRAY OFF",
                   f"MOVE X50.00 Y{TRAVEL_Y_MM - 90:.2f}"])
check("X can be flipped",
      sc.translate(["G0 X50 Y50"], flip_x=True)[0].startswith(f"MOVE X{TRAVEL_X_MM - 50:.2f} "))
check("spray left on is closed", sc.translate(["M3"])[-1] == "SPRAY OFF")
check("past the X travel is refused", refused([f"G1 X{TRAVEL_X_MM + 10} Y50"]))
check("negative position is refused", refused(["G0 X-10 Y50"]))
check("unknown command is refused", refused(["G0 X1 Y1", "G2 X5 Y5"]))
check("move without Y is refused", refused(["G1 X5"]))
check("junk in a move is refused", refused(["G1 X5 Y5 hello"]))
check("homing refused without switches", refused(["G28"]))
check("homing allowed when asked", sc.translate(["G28"], homing=True) == ["HOME"])

arduino, error = run(commands)
check("all commands sent in order", error is None and arduino.received == ["SPRAY OFF"] + commands)
check("spray is on only for the paint move",
      arduino.spray_moves == [commands[2]] and not arduino.spraying)

arduino, error = run(commands, fail_on=commands[2])
check("error reply stops the run", error is not None and commands[4] not in arduino.received)
check("error reply closes the spray", arduino.received[-2:] == ["STOP", "SPRAY OFF"])

arduino, error = run(commands, silent_on=commands[2])
check("no reply stops without resending",
      error is not None and arduino.received.count(commands[2]) == 1
      and arduino.received[-2:] == ["STOP", "SPRAY OFF"])

arduino, error = run(commands, interrupt_on=commands[2])
check("Ctrl+C closes the spray",
      isinstance(error, KeyboardInterrupt) and arduino.received[-2:] == ["STOP", "SPRAY OFF"])

arduino, error = run(commands, banner=b"Ready. Plates on the marks? Type 10 to start.\r\n")
check("jog sketch gets nothing", error is not None and arduino.received == [])

# A real plan from the toolpath stage: wall bigger than the reach, with a window.
wall = [[(0, 0), (1371.6, 0), (1371.6, 2743.2), (0, 2743.2)]]
window = [[(300, 300), (600, 300), (600, 700), (300, 700)]]
plan = generate_toolpath(wall, window)
gcode = events_to_gcode(plan["events"])
real = sc.translate(gcode)
arduino, error = run(real)
xs = [float(c.split()[1][1:]) for c in real if c.startswith("MOVE")]
check(f"real toolpath runs ({len(gcode)} lines)", len(gcode) > 100 and error is None)
check(f"real toolpath stays within X ({min(xs):g} to {max(xs):g} mm)",
      0 <= min(xs) and max(xs) <= TRAVEL_X_MM)
check("real toolpath ends with spray off", not arduino.spraying and real[-1] == "SPRAY OFF")

with tempfile.TemporaryDirectory() as folder:
    saved = pathlib.Path(folder, "reply.json")
    saved.write_text(json.dumps({"gcode": program}), encoding="utf-8-sig")
    check("reads a saved API reply", sc.load_gcode(saved) == program)

print(f"\n{len(failures)} failed" if failures else "\nAll passed")
sys.exit(1 if failures else 0)
