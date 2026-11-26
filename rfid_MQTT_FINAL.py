import RPi.GPIO as GPIO
import paho.mqtt.client as mqtt
from mfrc522 import SimpleMFRC522
import time

leitor = SimpleMFRC522()

MQTT_BROKER = "10.42.0.1"
MQTT_PORT = 1883
MQTT_TOPIC = "RaspRFID/data"

client = mqtt.Client()

client.connect(
    MQTT_BROKER,
    MQTT_PORT,
    60
)

try:
    print("Leitor RFID iniciado.")
    print("Aproxime uma tag...\n")

    while True:

        leitor.READER.MFRC522_Init()

        id, _ = leitor.read()

        print(f"ID da tag: {id}")

        client.publish(
            MQTT_TOPIC,
            str(id)
        )

        print("Leitura enviada pelo MQTT.\n")

        time.sleep(3)

except KeyboardInterrupt:
    print("\nPrograma encerrado pelo usuário.")

finally:
    GPIO.cleanup()
    client.disconnect()
