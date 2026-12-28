"""Clickable controller for x_sync_jog.ino (both X motors).

The buttons send the same text commands you would type in the Serial Monitor,
so close the Serial Monitor first: only one program can use the port.
"""
import csv
import datetime
import pathlib
import tkinter as tk
from tkinter import messagebox, ttk

import serial                      # pip install pyserial  (NOT "serial")
from serial.tools import list_ports

# Every finished move is saved here.
LOG_FILE = pathlib.Path(__file__).with_name("x_jog_log.csv")


class Controller:
    def __init__(self, root):
        self.root = root
        self.port = None
        self.buffer = b""
        self.busy = True           # True until the Arduino is ready for a command
        self.position = 0.0
        self.last_command = ""
        self.end_point = self.last_end_point()

        root.title("AURA X jog controller")
        root.resizable(False, False)

        top = tk.Frame(root, padx=10, pady=8)
        top.pack(fill="x")
        self.port_box = ttk.Combobox(top, width=30, state="readonly")
        self.port_box.pack(side="left")
        self.button(top, "Refresh", self.refresh).pack(side="left", padx=4)
        self.connect_btn = self.button(top, "Connect", self.toggle_connect)
        self.connect_btn.pack(side="left")

        self.status = tk.Label(root, text="Not connected", font=("Segoe UI", 14))
        self.status.pack(pady=4)

        steps = tk.Frame(root)
        steps.pack()
        tk.Label(steps, text="Move by (mm):").pack(side="left")
        self.step = tk.IntVar(value=10)
        for mm in (1, 10, 50, 100):
            tk.Radiobutton(steps, text=str(mm), variable=self.step, value=mm,
                           takefocus=0).pack(side="left")

        pad = tk.Frame(root, padx=10, pady=10)
        pad.pack()
        big = {"width": 12, "height": 3, "font": ("Segoe UI", 11)}
        self.button(pad, "▲ Up\n(no Y yet)", None, state="disabled",
                    **big).grid(row=0, column=1, padx=3, pady=3)
        away = self.button(pad, "◀ Away from\nmotors", lambda: self.move(1), **big)
        away.grid(row=1, column=0, padx=3, pady=3)
        stop = self.button(pad, "STOP", self.stop, bg="#c62828", fg="white",
                           activebackground="#8e0000", activeforeground="white", **big)
        stop.grid(row=1, column=1, padx=3, pady=3)
        toward = self.button(pad, "Toward ▶\nmotors", lambda: self.move(-1), **big)
        toward.grid(row=1, column=2, padx=3, pady=3)
        self.button(pad, "▼ Down\n(no Y yet)", None, state="disabled",
                    **big).grid(row=2, column=1, padx=3, pady=3)

        bottom = tk.Frame(root, pady=4)
        bottom.pack()
        back = self.button(bottom, "Back to marks", lambda: self.command("back"))
        back.pack(side="left", padx=4)
        release = self.button(bottom, "Release motors", lambda: self.command("off"))
        release.pack(side="left", padx=4)
        zero = self.button(bottom, "Set 0 here", self.zero)
        zero.pack(side="left", padx=4)
        end = self.button(root, "Save END POINT", self.save_end, width=30, height=2)
        end.pack(pady=4)
        self.go_btn = self.button(root, "", self.go_end, width=30, height=2)
        self.go_btn.pack(pady=4)
        self.show_end_point()
        self.action_buttons = [away, toward, back, release, zero, end]

        self.log = tk.Text(root, height=7, width=52, state="disabled")
        self.log.pack(padx=10, pady=8)

        root.bind("<Left>", lambda e: self.move(1))
        root.bind("<Right>", lambda e: self.move(-1))
        root.bind("<space>", lambda e: self.stop())
        root.bind("<Escape>", lambda e: self.stop())
        root.protocol("WM_DELETE_WINDOW", self.close)

        self.refresh()
        self.update_buttons()
        self.poll()

    def button(self, parent, text, action, **options):
        return tk.Button(parent, text=text, command=action, takefocus=0, **options)

    def refresh(self):
        ports = [f"{p.device} - {p.description}" for p in list_ports.comports()]
        self.port_box["values"] = ports
        if ports:
            arduino = [i for i, p in enumerate(ports) if "Arduino" in p or "CH340" in p]
            self.port_box.current(arduino[0] if arduino else 0)
        else:
            self.port_box.set("")

    def toggle_connect(self):
        if self.port:
            self.disconnect()
            return
        name = self.port_box.get().split(" - ")[0]
        if not name:
            messagebox.showerror("No port", "Plug in the Arduino, then press Refresh.")
            return
        try:
            self.port = serial.Serial(name, 115200, timeout=0, write_timeout=1)
        except serial.SerialException as error:
            messagebox.showerror("Cannot open port",
                                 f"{error}\n\nIs the Serial Monitor still open?")
            return
        self.buffer = b""
        self.busy = True           # opening the port restarts the board
        self.position = 0.0
        self.connect_btn.config(text="Disconnect")
        self.status.config(text="Waiting for the Arduino...")
        self.update_buttons()

    def disconnect(self):
        if self.port:
            try:
                self.port.close()
            except serial.SerialException:
                pass
        self.port = None
        self.busy = True
        self.connect_btn.config(text="Connect")
        self.status.config(text="Not connected")
        self.update_buttons()

    def send(self, text):
        if not self.port:
            return
        try:
            self.port.write((text + "\n").encode())
            self.write_log("> " + text)
        except serial.SerialException as error:
            self.write_log(f"Connection lost: {error}")
            self.disconnect()

    def command(self, text):
        # One command at a time: anything sent during a move would stop it.
        if self.port and not self.busy:
            self.busy = True
            self.update_buttons()
            self.last_command = text
            self.send(text)

    def move(self, sign):
        self.command(str(sign * self.step.get()))

    def stop(self):
        self.send("s")             # always allowed, even while moving

    def zero(self):
        if messagebox.askyesno("Set 0 here", "Make the current spot the new 0?\n"
                               "The travel limits are measured from it."):
            self.command("zero")

    def record(self, event):
        try:
            new = not LOG_FILE.exists()
            with LOG_FILE.open("a", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                if new:
                    writer.writerow(["time", "event", "position_mm"])
                now = datetime.datetime.now().isoformat(timespec="seconds")
                writer.writerow([now, event, f"{self.position:.2f}"])
            return True
        except OSError as error:   # for example, the file is open in Excel
            self.write_log(f"NOT SAVED: {error}")
            return False

    def save_end(self):
        if self.port and not self.busy and self.record("END POINT"):
            self.end_point = round(self.position, 2)
            self.show_end_point()
            self.update_buttons()
            self.write_log(f"End point saved: {self.position:.2f} mm")

    def last_end_point(self):
        """The newest END POINT in the log file, or None if there is none."""
        found = None
        try:
            with LOG_FILE.open(newline="", encoding="utf-8") as file:
                for row in csv.DictReader(file):
                    if row.get("event") == "END POINT":
                        found = float(row["position_mm"])
        except (OSError, ValueError, TypeError, KeyError, csv.Error):
            pass
        return found

    def show_end_point(self):
        where = "none saved" if self.end_point is None else f"{self.end_point:.2f} mm"
        self.go_btn.config(text=f"Go to END POINT ({where})")

    def go_end(self):
        if not self.port or self.busy or self.end_point is None:
            return
        distance = self.end_point - self.position
        if abs(distance) < 0.01:
            self.write_log("Already at the end point.")
            return
        way = "away from" if distance > 0 else "toward"
        if messagebox.askyesno(
                "Go to END POINT",
                f"The screen says {self.position:.2f} mm from the marks.\n"
                "Is that where both plates really are?\n\n"
                f"They will move {abs(distance):.2f} mm {way} the motors."):
            self.command(f"{distance:.2f}")

    def handle_line(self, line):
        self.write_log(line)
        if line.startswith("Ready"):
            self.busy = False
            self.status.config(text="Ready. 0.00 mm from the marks")
            self.record("connected (0 = current spot)")
        elif line.startswith("Position:"):
            self.busy = False
            self.position = float(line.split()[1])
            self.status.config(text=f"{self.position:.2f} mm from the marks")
            self.record(self.last_command)
        elif self.busy and line.startswith("Unknown"):
            self.busy = False
        self.update_buttons()

    def poll(self):
        if self.port:
            try:
                self.buffer += self.port.read(self.port.in_waiting or 0)
            except (serial.SerialException, OSError) as error:
                self.write_log(f"Connection lost: {error}")
                self.disconnect()
            while b"\n" in self.buffer:
                raw, self.buffer = self.buffer.split(b"\n", 1)
                self.handle_line(raw.decode(errors="replace").strip())
        self.root.after(50, self.poll)

    def update_buttons(self):
        state = "normal" if self.port and not self.busy else "disabled"
        for button in self.action_buttons:
            button.config(state=state)
        self.go_btn.config(state=state if self.end_point is not None else "disabled")

    def write_log(self, text):
        self.log.config(state="normal")
        self.log.insert("end", text + "\n")
        self.log.see("end")
        self.log.config(state="disabled")

    def close(self):
        if self.port and abs(self.position) > 0.01 and not messagebox.askyesno(
                "Not on the marks",
                f"The plates are {self.position:.2f} mm from the marks. Close anyway?"):
            return
        self.disconnect()
        self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    Controller(window)
    window.mainloop()
