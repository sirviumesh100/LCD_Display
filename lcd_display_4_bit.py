import RPi.GPIO as GPIO
import time

# Pin setup
RS = 26; E = 19
D4 = 13; D5 = 6; D6 = 5; D7 = 21
BL = 15

LCD_WIDTH = 16
CMD = 0; CHR = 1

L1 = 0x80
L2 = 0xC0

def pulse():
    GPIO.output(E, True)
    time.sleep(0.00005)
    GPIO.output(E, False)

def send_byte(value, mode):
    GPIO.output(RS, mode)

    for nibble in [(value >> 4), (value & 0xF)]:
        GPIO.output(D4, nibble & 1 << 0)
        GPIO.output(D5, nibble & 1 << 1)
        GPIO.output(D6, nibble & 1 << 2)
        GPIO.output(D7, nibble & 1 << 3)
        pulse()

def lcd_init():
    GPIO.setmode(GPIO.BCM)
    for p in [RS,E,D4,D5,D6,D7,BL]:
        GPIO.setup(p, GPIO.OUT)

    for cmd in [0x33,0x32,0x28,0x0C,0x06,0x01]:
        send_byte(cmd, CMD)

def lcd_print(text, line):
    send_byte(line, CMD)
    text = text.ljust(16)
    for c in text:
        send_byte(ord(c), CHR)

def main():
    lcd_init()
    lcd_print("Raspberry Pi", L1)
    lcd_print("16x2 LCD Demo", L2)
    time.sleep(5)

if __name__ == '__main__':
    main()

