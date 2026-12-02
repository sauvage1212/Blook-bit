from microbit import *
import radio

uart.init(baudrate=115200)
radio.config(group=1)
radio.on()

while True:
    if uart.any():
        raw_data = uart.read()
        if raw_data:
            message = str(raw_data, 'utf-8').strip()
            radio.send(message)
    radio_message = radio.receive()
    if radio_message:
        print(radio_message + "/e")
