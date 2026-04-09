#include <WiFi.h>
#include <WiFiUdp.h>

#define IR_PIN 34
#define LED_PIN 21   

const char* ssid = "Sybau";
const char* password = "03122016praN";

const char* serverIP = "172.21.49.65";
const int port = 5005;

WiFiUDP udp;

int vehicleCount = 0;
bool lastState = HIGH;

void setup() {
  Serial.begin(115200);
  delay(2000);

  pinMode(IR_PIN, INPUT);
  pinMode(LED_PIN, OUTPUT);   

  digitalWrite(LED_PIN, LOW); 

  WiFi.begin(ssid, password);
  Serial.print("Connecting");

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println("\nConnected!");
}

void loop() {
  int currentState = digitalRead(IR_PIN);

  if (lastState == HIGH && currentState == LOW) {
    vehicleCount++;

  
    if (vehicleCount > 5) {
      digitalWrite(LED_PIN, HIGH);  
    } else {
      digitalWrite(LED_PIN, LOW);   
    }

    String json = "{\"node\":\"Intersection_1\",\"count\":" + String(vehicleCount) + "}";

    udp.beginPacket(serverIP, port);
    udp.print(json);
    udp.endPacket();

    Serial.println(json);
    delay(300);
  }

  lastState = currentState;
}