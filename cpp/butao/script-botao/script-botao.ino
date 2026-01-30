const int b = 8;
const int bb = 9;
const int bbb = 10;
const int bbbb = 11;

void setup() {
  pinMode(b, INPUT_PULLUP);
  pinMode(bb, INPUT_PULLUP);
  pinMode(bbb, INPUT_PULLUP);
  pinMode(bbbb, INPUT_PULLUP);
  Serial.begin(9600);
}

void loop() {

  bool sb = digitalRead(b);
  bool sbb = digitalRead(bb);
  bool sbbb = digitalRead(bbb);
  bool sbbbb = digitalRead(bbbb);

 if (!sb) {
    Serial.println("Botao 1 pressionado!");
  } else if (!sbb) {
    Serial.println("Botao 2 pressionado!");
  } else if (!sbbb) {
    Serial.println("Botao 3 pressionado!");
  } else if (!sbbbb) {
    Serial.println("Botao 4 pressionado!");
  }

  delay(100);
}
