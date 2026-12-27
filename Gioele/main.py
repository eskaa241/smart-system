from machine import Pin,ADC,SPI,PWM,I2C
from ssd1306 import SSD1306_I2C
from micropython import const
from utime import sleep_ms
import max7219
import framebuf

"""
Pin List
Pin0+1 | OLED   | SDA SCL
 Pin28 | Keypad | ADC
 Pin27 | LDR    | ADC
 Pin26 | NTC    | ADC
Pin22  | Servo  | GPIO (5V)
Pin21  | PIR    | GPIO (5V)
# Pin? | LED    | GPIO
"""
led=Pin("LED",Pin.OUT)
keypad=ADC(Pin(28))
ldr=ADC(Pin(27)) #100Ω split
ntc=ADC(Pin(26)) #10kΩ split
servo=PWM(Pin(22))
pir=Pin(21,Pin.IN)

led.value(0)
i2c=I2C(0,sda=Pin(0),scl=Pin(1),freq=400000)
oled=SSD1306_I2C(128,64,i2c)
servo.freq(50)
def servoset(percent): servo.duty_u16(int(1638+65.54*percent))

def post():
    print("meow world hello everynyan")
    oled.text(f"  meow world!!  ",0,24)
    oled.show()
    print("> Press any key to continue...")
    while readhw()[0]=="N":
        sleep_ms(50)
    print("> Waiting for PIR motion input...")
    while readhw()[3]==0:
        sleep_ms(200)
    print("PIR motion input detected.")
    print("> Press S if servo moves.")
    for _ in range(5):
        servoset(0)
        sleep_ms(500)
        servoset(100)
        for _ in range(100):
            if readhw()[0]=="S":
                break
            sleep_ms(50)
        else:
            continue
        break
    else:
        print("Hardware test failed. No servo output confirmation.")
        return -1
    print("Servo output confirmed.")
    data=readhw()
    print(f"Temperature: {data[1]}\nLight: {data[2]}")
    return 0

def readhw():
    key=keypad.read_u16()
    light=ldr.read_u16()
    temp=25+(ntc.read_u16()-32768)/631
    lux=10*(300*light/(65536-light))**1.43
    if key<5000:
        key="L"
    elif key<15000:
        key="U"
    elif key<27000:
        key="D"
    elif key<40000:
        key="R"
    elif key<57000:
        key="S"
    else:
        key="N"
    return [key,round(temp,3),lux,pir.value()] #returns list met keypad key, temp ℃, lichtniveau approx, pir-waarde

post()