// Broches du MUX
const int S0 = 2, S1 = 3, S2 = 4, S3 = 5, EN = 6;
const int SIG = A0;

// Lignes de l'encodeur vers la carte (via 220 ohms)
const int ENC_A = 8, ENC_B = 9;

// 0 = ligne au GND, 1 = ligne relachee (pull-up de la carte)
void ligne(int pin, int valeur) {
  if (valeur == 0) {
    digitalWrite(pin, LOW);
    pinMode(pin, OUTPUT);
  } else {
    pinMode(pin, INPUT);         // jamais HIGH : la carte est en 3,3 V
  }
}

// Un etat de la quadrature, puis 20 ms
void pas(int a, int b) {
  ligne(ENC_A, a);
  ligne(ENC_B, b);
  delay(20);
}

void setup() {
  Serial.begin(115200);
  Serial.setTimeout(50);         // parseInt attend 50 ms max

  pinMode(S0, OUTPUT);
  pinMode(S1, OUTPUT);
  pinMode(S2, OUTPUT);
  pinMode(S3, OUTPUT);
  pinMode(EN, OUTPUT);
  digitalWrite(EN, LOW);         // MUX actif
  pinMode(SIG, INPUT);           // jamais INPUT_PULLUP

  ligne(ENC_A, 1);               // encodeur au repos
  ligne(ENC_B, 1);
}

void loop() {
  if (Serial.available()) {
    char lettre = Serial.read();
    if (lettre == '\n' || lettre == '\r') return;   // on ignore les retours a la ligne
    int n = Serial.parseInt();

    if (lettre == 'M') {                         // M3 : canal 3 du MUX
      digitalWrite(S0, bitRead(n, 0));
      digitalWrite(S1, bitRead(n, 1));
      digitalWrite(S2, bitRead(n, 2));
      digitalWrite(S3, bitRead(n, 3));
      delay(5);
      Serial.println("OK");
    }
    else if (lettre == 'D') {                    // D5 : 5 crans a droite
      for (int i = 0; i < n; i++) {
        pas(0, 1); pas(0, 0); pas(1, 0); pas(1, 1);
      }
      Serial.println("OK");
    }
    else if (lettre == 'G') {                    // G5 : 5 crans a gauche
      for (int i = 0; i < n; i++) {
        pas(1, 0); pas(0, 0); pas(0, 1); pas(1, 1);
      }
      Serial.println("OK");
    }
  }
}