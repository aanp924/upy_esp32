from machine import Pin, PWM
import time

# Define the GPIO pin connected to the servo's control signal
servo_pin = Pin(16) # Example: GP15 on Raspberry Pi Pico

# Create a PWM object for the servo pin
pwm = PWM(servo_pin)

# Set the PWM frequency to 50 Hz (standard for most hobby servos)
pwm.freq(50)

# Function to set the servo angle
def set_servo_angle(angle):
    # Map the angle (0-180) to the appropriate duty cycle range
    # These values (1638 and 8191) are common for SG90 with 50Hz PWM
    # and a 16-bit duty cycle range (0-65535)
    duty = int(1638 + (angle / 180) * (8191 - 1638))
    pwm.duty_u16(duty)

# Example usage:
while True:
    set_servo_angle(0)   # Move to 0 degrees
    time.sleep(1)
    set_servo_angle(90)  # Move to 90 degrees
    time.sleep(1)
    set_servo_angle(45)  # Move to 90 degrees
    time.sleep(1)
    set_servo_angle(180) # Move to 180 degrees
    time.sleep(1)

def interval_mapping(x, in_min, in_max, out_min, out_max):
    """
    Maps a value from one range to another.
    This function is useful for converting servo angle to pulse width.
    """
    return (x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min


def servo_write(pin, angle):
    """
    Moves the servo to a specific angle.
    The angle is converted to a suitable duty cycle for the PWM signal.
    """
    pulse_width = interval_mapping(
        angle, 0, 180, 0.5, 2.5
    )  # Map angle to pulse width in ms
    duty = int(
        interval_mapping(pulse_width, 0, 20, 0, 65535)
    )  # Map pulse width to duty cycle
    pin.duty_u16(duty)  # Set PWM duty cycle

"""
# Main loop to continuously move the servo
while True:
    # Sweep the servo from 0 to 180 degrees
    for angle in range(180):
        servo_write(servo, angle)
        time.sleep_ms(20)  # Short delay for smooth movement

    # Sweep the servo back from 180 to 0 degrees
    for angle in range(180, -1, -1):
        servo_write(servo, angle)
        time.sleep_ms(20)  # Short delay for smooth movement
"""