from microbit import *
import radio

radio.config(group=1)
radio.on()

unique_id = "SamGon42*&^£"
radio.send(unique_id)
display.show(Image.SILLY)

while True:
    message = radio.receive()
    if message == "question":
        answer = 1
        display.show("a")
        while True:
            if button_a.was_pressed():
                answer += 1
                if answer == 2:
                    display.show("b")
                elif answer == 3:
                    display.show("c")
                elif answer == 4:
                    display.show("d")
                elif answer == 5:
                    answer = 1
                    display.show("a")
            if button_b.was_pressed():
                radio.send(str(answer) + unique_id)
                display.clear()
                break
