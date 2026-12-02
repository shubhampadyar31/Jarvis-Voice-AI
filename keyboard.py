import keyboard
from time import sleep

def volumeup():
    for _ in range(5):
        keyboard.press_and_release("volume up")
        sleep(0.1)

def volumedown():
    for _ in range(5):
        keyboard.press_and_release("volume down")
        sleep(0.1)
