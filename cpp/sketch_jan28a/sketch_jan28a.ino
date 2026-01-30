const int potPin = A0;

void setup() {
  Serial.begin(9600);
}

void loop() {
  int pot = analogRead(potPin);          // 0–1023
  int volume = map(pot, 0, 1023, 0, 100);

  Serial.println(volume);
  delay(50);
}
