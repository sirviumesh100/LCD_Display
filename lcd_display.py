 
import RPi.GPIO as GPIO
import time

# GPIO → LCD pin mapping (8-bit mode)
# Change the pin as per your connections
LCD_RS = 26
LCD_E  = 19

LCD_D0 = 13, LCD_D1 = 6, LCD_D2 = 5, LCD_D3 = 11
LCD_D4 = 9, LCD_D5 = 10, LCD_D6 = 22, LCD_D7 = 27

data_pins = [LCD_D0, LCD_D1, LCD_D2, LCD_D3,
             LCD_D4, LCD_D5, LCD_D6, LCD_D7]

LCD_LINE_1 = 0x80   # Address for first LCD line
LCD_LINE_2 = 0xC0   # Address for second LCD line

def pulse_enable():
    GPIO.output(LCD_E, True)
    time.sleep(0.0005)
    GPIO.output(LCD_E, False)
    time.sleep(0.0005)

def send_byte(value, mode):
    GPIO.output(LCD_RS, mode)

    # Set 8 data pins
    for i in range(8):
        GPIO.output(data_pins[i], bool(value & (1 << i)))

    pulse_enable()

def lcd_init():
    GPIO.setmode(GPIO.BCM)

    all_pins = [LCD_RS, LCD_E] + data_pins
    for pin in all_pins:
        GPIO.setup(pin, GPIO.OUT)
        GPIO.output(pin, False)

    # Initialize LCD (8-bit mode)
    send_byte(0x38, 0)  # Function Set: 8-bit, 2 line
    send_byte(0x0C, 0)  # Display ON, Cursor OFF
    send_byte(0x01, 0)  # Clear display
    time.sleep(0.002)

def lcd_string(message, line):
    send_byte(line, 0)
    message = message.ljust(16)
    for char in message:
        send_byte(ord(char), 1)

def main():
    lcd_init()

    # Take user input
    line1 = input("Enter text for Line 1: ")
    line2 = input("Enter text for Line 2: ")

    lcd_string(line1, LCD_LINE_1)
    lcd_string(line2, LCD_LINE_2)

    print("Text displayed on LCD!")

if __name__ == "__main__":
    main()

