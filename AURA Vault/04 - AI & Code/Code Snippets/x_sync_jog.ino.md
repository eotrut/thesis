---
tags: [code, arduino, test]
created: 2026-12-28
status: in-use
---
# x_sync_jog.ino

> Manual jog sketch for the dual-X sync test ([[🧪 Calibration & Testing Log]] §6). Run 2026-12-28: both plates moved away from the motors, in sync (per Kurt). Motor 1 = pins 3/4/5, Motor 2 = pins 6/7/8.

```cpp
// x_sync_jog.ino - drive both X motors by hand from the Serial Monitor.
// Put both plates on their pencil marks first. That spot is 0.
//
// Serial Monitor: 115200 baud, line ending "Newline"
//   10     move both 10 mm away from the motors
//   -10    move both 10 mm toward the motors
//   back   return to the pencil marks
//   s      stop while moving
//   zero   call the current spot 0
//   off    release the motors      on   hold them again

const int M1_STEP = 3, M1_DIR = 4, M1_EN = 5;   // Motor 1 (top)
const int M2_STEP = 6, M2_DIR = 7, M2_EN = 8;   // Motor 2 (bottom)

// The motors face each other, so Motor 2 gets the opposite DIR signal.
const bool M2_INVERT = true;
// If 10 moves BOTH plates toward the motors, change HIGH to LOW.
const int AWAY_LEVEL = HIGH;

const float STEPS_PER_MM = 80.0;    // 3200 pulses/rev, 40 mm per rev
const int START_DELAY_US = 300;     // start and end speed, about 40 mm/s
const int CRUISE_DELAY_US = 100;    // top speed, about 100 mm/s. Bigger = slower.
const float MAX_AWAY_MM = 900.0;    // farthest away from the motors
const float MAX_TOWARD_MM = 100.0;  // farthest toward the motors

long posSteps = 0;

void setMotors(bool on) {
  digitalWrite(M1_EN, on ? LOW : HIGH);   // ENA is active-low
  digitalWrite(M2_EN, on ? LOW : HIGH);
}

void printPos() {
  Serial.print("Position: ");
  Serial.print(posSteps / STEPS_PER_MM, 2);
  Serial.println(" mm from the marks");
}

void clearInput() {
  delay(20);
  while (Serial.available()) Serial.read();
}

// Both motors are pulsed in the same loop, so they always get the same count.
void moveSteps(long steps) {
  if (steps == 0) return;
  bool away = steps > 0;
  int level1 = away ? AWAY_LEVEL : !AWAY_LEVEL;
  int level2 = M2_INVERT ? !level1 : level1;

  setMotors(true);
  digitalWrite(M1_DIR, level1);
  digitalWrite(M2_DIR, level2);
  delay(5);
  clearInput();

  long count = labs(steps);
  for (long i = 0; i < count; i++) {
    if (Serial.available()) {          // anything typed = stop
      Serial.println("Stopped.");
      clearInput();
      return;
    }
    digitalWrite(M1_STEP, HIGH);
    digitalWrite(M2_STEP, HIGH);
    delayMicroseconds(5);
    digitalWrite(M1_STEP, LOW);
    digitalWrite(M2_STEP, LOW);
    long edge = min(i, count - 1 - i);      // steps from the nearer end of the move
    long wait = START_DELAY_US - edge / 8;  // speeds up and slows down over 20 mm
    if (wait < CRUISE_DELAY_US) wait = CRUISE_DELAY_US;
    delayMicroseconds(wait);
    posSteps += away ? 1 : -1;
  }
}

void setup() {
  pinMode(M1_STEP, OUTPUT); pinMode(M1_DIR, OUTPUT); pinMode(M1_EN, OUTPUT);
  pinMode(M2_STEP, OUTPUT); pinMode(M2_DIR, OUTPUT); pinMode(M2_EN, OUTPUT);
  setMotors(false);                    // motors free until the first move
  Serial.begin(115200);
  Serial.println("Ready. Plates on the marks? Type 10 to start.");
}

void loop() {
  if (!Serial.available()) return;
  String cmd = Serial.readStringUntil('\n');
  cmd.trim();
  cmd.toLowerCase();
  if (cmd.length() == 0) return;

  if (cmd == "off") {
    setMotors(false);
    Serial.println("Motors released. If you push a plate, re-mark and type zero.");
  } else if (cmd == "on") {
    setMotors(true);
  } else if (cmd == "zero") {
    posSteps = 0;
  } else if (cmd == "back") {
    moveSteps(-posSteps);
  } else if (cmd != "s") {
    float mm = cmd.toFloat();
    if (mm == 0) {
      Serial.println("Unknown command.");
      return;
    }
    long steps = lround(mm * STEPS_PER_MM);
    long target = posSteps + steps;
    if (target > lround(MAX_AWAY_MM * STEPS_PER_MM) ||
        target < -lround(MAX_TOWARD_MM * STEPS_PER_MM)) {
      Serial.println("Refused: past the limit from the marks.");
    } else {
      moveSteps(steps);
    }
  }
  printPos();
}
```
