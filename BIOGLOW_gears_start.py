#!/usr/bin/env pybricks-micropython
# ריצת דוגמה ל-GearsBot על שולחן BIOGLOW
# רובוט: BIOGLOW_robot_SPIKE.json | עולם: BIOGLOW_world_left.json
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor, ColorSensor, GyroSensor, UltrasonicSensor
from pybricks.parameters import Port, Stop, Direction, Color
from pybricks.tools import wait
from pybricks.robotics import DriveBase

ev3 = EV3Brick()
left_motor = Motor(Port.A)
right_motor = Motor(Port.B)
arm_c = Motor(Port.C)
arm_d = Motor(Port.D)
color_left = ColorSensor(Port.S1)
color_right = ColorSensor(Port.S2)
gyro = GyroSensor(Port.S3)
distance = UltrasonicSensor(Port.S4)

drive_base = DriveBase(left_motor, right_motor, wheel_diameter=56, axle_track=112)
# ב-GearsBot חייבים לתת את כל 4 הערכים: מהירות, תאוצה, קצב סיבוב, תאוצת סיבוב
drive_base.settings(300, 600, 120, 400)

def gyro_turn(target):
    """סיבוב מדויק לפי הג'ירו עד לזווית target (חיובי = ימינה): מהר בהתחלה, לאט בסוף"""
    while abs(target - gyro.angle()) > 1:
        error = target - gyro.angle()
        rate = max(15, min(90, abs(error) * 2))
        drive_base.drive(0, rate if error > 0 else -rate)
        wait(5)
    drive_base.stop()
    wait(100)


def gyro_straight(distance, heading, speed=200):
    """נסיעה ישרה למרחק (מ"מ, שלילי = אחורה) תוך שמירה על כיוון לפי הג'ירו"""
    drive_base.reset()
    direction = 1 if distance >= 0 else -1
    while abs(drive_base.distance()) < abs(distance):
        correction = (heading - gyro.angle()) * 3
        drive_base.drive(direction * speed, correction)
        wait(5)
    drive_base.stop()
    wait(100)


def drive_to_black(heading, speed=150, max_distance=1500):
    """נסיעה ישרה עד קו שחור (5 קריאות כהות ברצף, כדי לא לעצור על צל של עץ)"""
    drive_base.reset()
    dark = 0
    while dark < 5 and abs(drive_base.distance()) < max_distance:
        drive_base.drive(speed, (heading - gyro.angle()) * 3)
        dark = dark + 1 if color_left.reflection() < 8 else 0
        wait(5)
    drive_base.stop()
    return drive_base.distance()


gyro.reset_angle(0)

# ריצת דוגמה: יציאה מאזור השיגור השמאלי, פנייה ימינה, נסיעה, זרוע, וחזרה הביתה
gyro_straight(300, 0)
gyro_turn(90)
gyro_straight(400, 90)
print("reflection here:", color_left.reflection(), color_right.reflection())

arm_c.run_angle(300, 90)
arm_c.run_angle(300, -90)

gyro_straight(-400, 90)
gyro_turn(0)
gyro_straight(-300, 0)
print("home, gyro:", gyro.angle())
