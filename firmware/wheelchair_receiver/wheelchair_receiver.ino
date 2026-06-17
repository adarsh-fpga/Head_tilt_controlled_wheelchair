#include <SPI.h>
#include <nRF24L01.h>
#include <RF24.h>

// Wheelchair receiver for the Head Tilt Controlled Wheelchair project.
// It stops automatically if no valid radio packet arrives within RADIO_TIMEOUT_MS.

const byte RADIO_ADDRESS[6] = "HTCW1";

const uint8_t CE_PIN = 9;
const uint8_t CSN_PIN = 10;

// L293D / dual H-bridge input pins.
const uint8_t LEFT_IN1 = 2;
const uint8_t LEFT_IN2 = 3;
const uint8_t RIGHT_IN1 = 4;
const uint8_t RIGHT_IN2 = 5;

// Optional enable pins. If your L293D enable pins are tied HIGH, leave these unused.
const uint8_t LEFT_ENABLE = 6;
const uint8_t RIGHT_ENABLE = 7;

const unsigned long RADIO_TIMEOUT_MS = 500;

RF24 radio(CE_PIN, CSN_PIN);
unsigned long lastPacketTime = 0;

struct ControlPacket {
  char command;
  int16_t x;
  int16_t y;
  int16_t z;
  uint32_t sequence;
};

void setMotorPins(bool leftForward, bool leftBackward, bool rightForward, bool rightBackward) {
  digitalWrite(LEFT_IN1, leftForward ? HIGH : LOW);
  digitalWrite(LEFT_IN2, leftBackward ? HIGH : LOW);
  digitalWrite(RIGHT_IN1, rightForward ? HIGH : LOW);
  digitalWrite(RIGHT_IN2, rightBackward ? HIGH : LOW);
}

void stopMotors() {
  setMotorPins(false, false, false, false);
}

void moveForward() {
  setMotorPins(true, false, true, false);
}

void moveBackward() {
  setMotorPins(false, true, false, true);
}

void turnLeft() {
  setMotorPins(false, true, true, false);
}

void turnRight() {
  setMotorPins(true, false, false, true);
}

void applyCommand(char command) {
  switch (command) {
    case 'F':
      moveForward();
      break;
    case 'B':
      moveBackward();
      break;
    case 'L':
      turnLeft();
      break;
    case 'R':
      turnRight();
      break;
    case 'S':
    default:
      stopMotors();
      break;
  }
}

void setupPins() {
  pinMode(LEFT_IN1, OUTPUT);
  pinMode(LEFT_IN2, OUTPUT);
  pinMode(RIGHT_IN1, OUTPUT);
  pinMode(RIGHT_IN2, OUTPUT);
  pinMode(LEFT_ENABLE, OUTPUT);
  pinMode(RIGHT_ENABLE, OUTPUT);

  digitalWrite(LEFT_ENABLE, HIGH);
  digitalWrite(RIGHT_ENABLE, HIGH);
  stopMotors();
}

void setupRadio() {
  if (!radio.begin()) {
    Serial.println(F("NRF24L01+ radio not detected."));
    while (true) {
      stopMotors();
      delay(1000);
    }
  }

  radio.setPALevel(RF24_PA_LOW);
  radio.setDataRate(RF24_250KBPS);
  radio.openReadingPipe(1, RADIO_ADDRESS);
  radio.startListening();
}

void setup() {
  Serial.begin(9600);
  delay(500);

  setupPins();
  setupRadio();
  lastPacketTime = millis();

  Serial.println(F("Wheelchair receiver ready."));
}

void loop() {
  if (radio.available()) {
    ControlPacket packet;
    radio.read(&packet, sizeof(packet));
    lastPacketTime = millis();

    applyCommand(packet.command);

    Serial.print(F("seq="));
    Serial.print(packet.sequence);
    Serial.print(F(" cmd="));
    Serial.print(packet.command);
    Serial.print(F(" dx="));
    Serial.print(packet.x);
    Serial.print(F(" dy="));
    Serial.println(packet.y);
  }

  if (millis() - lastPacketTime > RADIO_TIMEOUT_MS) {
    stopMotors();
  }
}

