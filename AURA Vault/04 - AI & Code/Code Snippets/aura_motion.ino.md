---
tags: [code, arduino, cpp, firmware]
created: 2026-12-28
status: draft
---
# aura_motion.ino

> Motion sketch for `backend/serial_ctrl.py` ([[🖥️ Serial Communication Protocol]]). Copy of `backend/tools/aura_motion/aura_motion.ino`.
>
> **Tested 2026-12-28:** compiles for the Mega 2560; in a simulated board with the real `serial_ctrl.py`, the sample file and a full generated toolpath passed. **First hardware run 2026-12-28 about 17:46** (`sample_stripes.gcode`, COM4, `--return`): Kurt reports it looks about right. X only, no sprayer connected.
>
> X only (0 to 900 mm, both motors from one loop). Y is read but not driven. Power-up position is X0: start on the pencil marks. Spray relay on pin 12 (also the board LED), flows only while moving; **nothing should be wired to it until its on/off level is checked.**

```cpp
// aura_motion.ino - the sketch that backend/serial_ctrl.py talks to.
//
//   MOVE X120.00 Y85.50    go there (mm from the start spot)
//   SPRAY ON / SPRAY OFF   spray during the moves that follow
//   STOP                   stop a move and close the spray
//   HOME                   refused: no limit switches yet
//
// Every command is answered with "ok" or "error: ...".
// Where the plates are when the board starts is X0: begin on the pencil marks.
// Y is read but not driven, because the Y rail is not mounted yet.

const int M1_STEP = 3, M1_DIR = 4, M1_EN = 5;   // Motor 1 (top)
const int M2_STEP = 6, M2_DIR = 7, M2_EN = 8;   // Motor 2 (bottom)
const int SPRAY_RELAY = 12;                     // also shown on the board LED
// Many relay boards switch on with LOW. Check yours before wiring the sprayer.
const int SPRAY_ON_LEVEL = HIGH;

const bool M2_INVERT = true;        // the motors face each other
const int AWAY_LEVEL = HIGH;

const float STEPS_PER_MM = 80.0;    // 3200 pulses/rev, 40 mm per rev
const float MAX_X_MM = 900.0;       // farthest from the pencil marks

const int START_DELAY_US = 300;     // travel: start and end speed, about 40 mm/s
const int CRUISE_DELAY_US = 100;    // travel: top speed, about 100 mm/s
const int PAINT_DELAY_US = 300;     // painting: one steady speed, about 40 mm/s

long posSteps = 0;
bool sprayWanted = false;           // set by SPRAY ON

// The spray only flows while the plates are moving, so it cannot pool.
void setRelay(bool open) {
  digitalWrite(SPRAY_RELAY, open ? SPRAY_ON_LEVEL : !SPRAY_ON_LEVEL);
  digitalWrite(LED_BUILTIN, open ? HIGH : LOW);
}

void setMotors(bool on) {
  digitalWrite(M1_EN, on ? LOW : HIGH);   // ENA is active-low
  digitalWrite(M2_EN, on ? LOW : HIGH);
}

// Returns false if something arrived on the serial port and the move stopped.
bool moveTo(long target) {
  long delta = target - posSteps;
  if (delta == 0) return true;
  bool away = delta > 0;
  int level1 = away ? AWAY_LEVEL : !AWAY_LEVEL;
  int level2 = M2_INVERT ? !level1 : level1;

  setMotors(true);
  digitalWrite(M1_DIR, level1);
  digitalWrite(M2_DIR, level2);
  delay(5);

  bool painting = sprayWanted;
  setRelay(painting);
  long count = labs(delta);
  for (long i = 0; i < count; i++) {
    if (Serial.available()) {          // the laptop only talks mid-move to stop
      setRelay(false);
      return false;
    }
    digitalWrite(M1_STEP, HIGH);
    digitalWrite(M2_STEP, HIGH);
    delayMicroseconds(5);
    digitalWrite(M1_STEP, LOW);
    digitalWrite(M2_STEP, LOW);

    long wait = PAINT_DELAY_US;
    if (!painting) {                   // travel moves speed up and slow down
      long edge = min(i, count - 1 - i);
      wait = START_DELAY_US - edge / 8;
      if (wait < CRUISE_DELAY_US) wait = CRUISE_DELAY_US;
    }
    delayMicroseconds(wait);
    posSteps += away ? 1 : -1;
  }
  setRelay(false);
  return true;
}

void fail(const char *why) {
  sprayWanted = false;
  setRelay(false);
  Serial.print("error: ");
  Serial.println(why);
}

// Reads the number after X or Y. False if it is not there.
bool readValue(const String &cmd, char key, float &value) {
  int i = cmd.indexOf(key);
  if (i < 0) return false;
  char c = cmd.charAt(i + 1);
  if (!isDigit(c) && c != '-') return false;
  value = cmd.substring(i + 1).toFloat();
  return true;
}

void setup() {
  pinMode(M1_STEP, OUTPUT); pinMode(M1_DIR, OUTPUT); pinMode(M1_EN, OUTPUT);
  pinMode(M2_STEP, OUTPUT); pinMode(M2_DIR, OUTPUT); pinMode(M2_EN, OUTPUT);
  pinMode(SPRAY_RELAY, OUTPUT);
  pinMode(LED_BUILTIN, OUTPUT);
  setRelay(false);
  setMotors(false);                    // motors free until the first move
  Serial.begin(115200);
  Serial.println("ok");                // the laptop waits for this
}

void loop() {
  if (!Serial.available()) return;
  String cmd = Serial.readStringUntil('\n');
  cmd.trim();
  cmd.toUpperCase();
  if (cmd.length() == 0) return;

  if (cmd == "SPRAY ON") {
    sprayWanted = true;
  } else if (cmd == "SPRAY OFF" || cmd == "STOP") {
    sprayWanted = false;
    setRelay(false);
  } else if (cmd == "HOME") {
    fail("no limit switches");
    return;
  } else if (cmd.startsWith("MOVE ")) {
    float x, y;
    if (!readValue(cmd, 'X', x) || !readValue(cmd, 'Y', y)) {
      fail("cannot read the move");
      return;
    }
    if (x < 0 || x > MAX_X_MM) {
      fail("X out of range");
      return;
    }
    if (!moveTo(lround(x * STEPS_PER_MM))) {
      fail("stopped");
      return;
    }
  } else {
    fail("unknown command");
    return;
  }
  Serial.println("ok");
}
```
