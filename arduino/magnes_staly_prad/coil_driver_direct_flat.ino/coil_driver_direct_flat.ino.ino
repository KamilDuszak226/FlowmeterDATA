#define MAG1_A 12
#define MAG1_B  8
#define MAG2_A  4
#define MAG2_B  2

void setup() {
  //LED
  pinMode(LED_BUILTIN, OUTPUT);
  //MAGNET 1 control pins
  pinMode(MAG1_A, OUTPUT);
  pinMode(MAG1_B, OUTPUT);
  //MAGNET 2 control pins
  pinMode(MAG2_A, OUTPUT);
  pinMode(MAG2_B, OUTPUT);


  // digitalWrite(LED_BUILTIN, HIGH);
  // digitalWrite(MAG1_A, HIGH);
  // digitalWrite(MAG1_B, LOW);
  // digitalWrite(MAG2_A, LOW);
  // digitalWrite(MAG2_B, HIGH);

}

void loop() {
   //N-S
  digitalWrite(LED_BUILTIN, HIGH);
  digitalWrite(MAG1_A, HIGH);
  digitalWrite(MAG1_B, LOW);
  digitalWrite(MAG2_A, LOW);
  digitalWrite(MAG2_B, HIGH);
  delay(2000);
  //S-N
  //digitalWrite(LED_BUILTIN, LOW);
  //digitalWrite(MAG1_A, LOW);
  //digitalWrite(MAG1_B, HIGH);
  //digitalWrite(MAG2_A, HIGH);
  //digitalWrite(MAG2_B, LOW);
  //delay(2000);
}
