#include <SPI.h>
#include <nRF24L01.h>
#include <RF24.h>

// Headband transmitter for the Head Tilt Controlled Wheelchair project.
// Keep the headband still during startup so the neutral position can be learned.

const byte RADIO_ADDRESS[6] = "HTCW1";

const uint8_t CE_PIN = 9;
const uint8_t CSN_PIN = 10;

const uint8_t X_PIN = A0;
const uint8_t Y_PIN = A1;
const uint8_t Z_PIN = A2;

const int CALIBRATION_SAMPLES = 120;
const int SAMPLE_DELAY_MS = 8;

// Tune these values after observing the Serial Monitor readings.
const int TILT_THRESHOLD = 80;
const int DEAD_ZONE = 45;

RF24 radio(CE_PIN, CSN_PIN);

struct ControlPacket {
  char command;
  int16_t x;
  int16_t y;
  int16_t z;
  uint32_t sequence;
};

int neutralX = 0;
int neutralY = 0;
int neutralZ = 0;
uint32_t sequenceNumber = 0;

int readAverage(uint8_t pin, int samples) {
  long total = 0;
  for (int i = 0; i < samples; i++) {
    total += analogRead(pin);
    delay(SAMPLE_DELAY_MS);
  }
  return total / samples;
}

void calibrateNeutralPosition() {
  Serial.println(F("Calibrating neutral head position..."));
  Serial.println(F("Keep the headband still."));

  neutralX = readAverage(X_PIN, CALIBRATION_SAMPLES);
  neutralY = readAverage(Y_PIN, CALIBRATION_SAMPLES);
  neutralZ = readAverage(Z_PIN, CALIBRATION_SAMPLES);

  Serial.print(F("Neutral X="));
  Serial.print(neutralX);
  Serial.print(F(" Y="));
  Serial.print(neutralY);
  Serial.print(F(" Z="));
  Serial.println(neutralZ);
}

char classifyCommand(int dx, int dy) {
  if (abs(dx) < DEAD_ZONE && abs(dy) < DEAD_ZONE) {
    return 'S';
  }

  // Common ADXL335 mounting: Y-axis maps forward/back and X-axis maps left/right.
  // Reverse signs here if your physical headband orientation is different.
  if (dy > TILT_THRESHOLD) {
    return 'F';
  }
  if (dy < -TILT_THRESHOLD) {
    return 'B';
  }
  if (dx > TILT_THRESHOLD) {
    return 'R';
  }
  if (dx < -TILT_THRESHOLD) {
    return 'L';
  }

  return 'S';
}

void setupRadio() {
  if (!radio.begin()) {
    Serial.println(F("NRF24L01+ radio not detected."));
    while (true) {
      delay(1000);
    }
  }

  radio.setPALevel(RF24_PA_LOW);
  radio.setDataRate(RF24_250KBPS);
  radio.setRetries(3, 5);
  radio.openWritingPipe(RADIO_ADDRESS);
  radio.stopListening();
}

void setup() {
  Serial.begin(9600);
  delay(500);

  setupRadio();
  calibrateNeutralPosition();

  Serial.println(F("Headband transmitter ready."));
}

void loop() {
  int x = analogRead(X_PIN);
  int y = analogRead(Y_PIN);
  int z = analogRead(Z_PIN);

  int dx = x - neutralX;
  int dy = y - neutralY;

  ControlPacket packet;
  packet.command = classifyCommand(dx, dy);
  packet.x = dx;
  packet.y = dy;
  packet.z = z - neutralZ;
  packet.sequence = sequenceNumber++;

  bool delivered = radio.write(&packet, sizeof(packet));

  Serial.print(F("cmd="));
  Serial.print(packet.command);
  Serial.print(F(" dx="));
  Serial.print(packet.x);
  Serial.print(F(" dy="));
  Serial.print(packet.y);
  Serial.print(F(" dz="));
  Serial.print(packet.z);
  Serial.print(F(" radio="));
  Serial.println(delivered ? F("ok") : F("fail"));

  delay(80);
}

