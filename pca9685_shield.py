from machine import Pin, I2C
from time import sleep
from pca9685.pca9685 import PCA9685
from pca9685.servo import Servos

# Initialize I2C
i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=100000)

# Initialize PCA9685
pwm = PCA9685(i2c)
pcaServo = Servos(i2c=i2c, address=0x40)
pinServ1 = 1 # aervo slot(0 -15)

pwm.freq(50)  # Set frequency to 50 Hz for servos

# Servo pulse range
SERVOMIN = 150  # Minimum pulse length
SERVOMAX = 600  # Maximum pulse length
pwm.reset()
pcaServo.release(index=pinServ1)
def set_servo_angle(channel, angle):
    """Convert angle (0-180) to pulse length and set PWM."""
    pulse = SERVOMIN + int((SERVOMAX - SERVOMIN) * angle / 180)
    pwm.channels[channel].duty_u16(pulse)


while True:
    # Sweep servo from 0 to 180 degrees
    for angle in range(0, 181, 10):
        #set_servo_angle(0, angle)
        pcaServo.position(index=pinServ1, degrees=angle)
        sleep(.01)    
pwm.reset()
pcaServo.release(index=pinServ1)          