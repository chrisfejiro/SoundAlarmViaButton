# ---------------------------------
# Python Script to Sound Alarm
# via Button Connected to Arduino
# ---------------------------------

import pyfirmata
import time
from winsound import Beep

# ---------------------------------
# Initialize Arduino (Update port if needed)
arduino_board = pyfirmata.Arduino("COM4")

# Set pin 2 as input (button) and pin 3 as output (LED or buzzer)
button_pin = arduino_board.digital[2]
alarm_pin = arduino_board.digital[3]

button_pin.mode = pyfirmata.INPUT

# Start iterator to read inputs
iterator = pyfirmata.util.Iterator(arduino_board)
iterator.start()

# ---------------------------------
print("\nALARM SYSTEM READY (Initial State: OFF)")

while True:
    button_state = button_pin.read()
    
    if button_state is True:
        print("\nALARM TRIGGERED!")
        for _ in range(10):
            Beep(500, 700)  # Frequency = 500Hz, Duration = 700ms
            alarm_pin.write(1)  # Turn on LED or buzzer
            time.sleep(0.05)
            alarm_pin.write(0)  # Turn off LED or buzzer
            time.sleep(0.05)
        print("\nALARM CYCLE COMPLETE. WAITING FOR NEXT TRIGGER...")
