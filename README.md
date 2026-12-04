# 🌿 BIOGLOW · אליהו ענבים · שמיר

## ⭐ הסימולטור שלנו: קוד Pybricks של SPIKE, בלי שינויים

### [▶ פתיחת הסימולטור](https://kelleritay.github.io/eliyhaoo-anavim/)

- מדביקים את קוד ה-Python מאפליקציית Pybricks כמו שהוא. אם בונים בבלוקים, מעתיקים את הקוד שהאפליקציה מייצרת.
- השולחן בקנה מידה אמיתי. מיקומי הדגמים נמדדו ישירות מקובץ קווי המתאר הרשמי של העונה (Wireframe & Grid). תמונת השטיח מ-[fll-practice](https://github.com/mrubens/fll-practice) (רישיון MIT).
- בזמן הניגון רואים מה כל חיישן רואה, גם על השולחן וגם בגרף לאורך הריצה, ואת הג'ירו ואת המנועים.
- **בדיקת יציבות** מריצה את אותה תוכנית 5 פעמים עם הסטיות של רובוט אמיתי, ומראה כמה הריצה עקבית.
- מסמנים לכל ריצה אילו משימות היא אמורה לבצע, ואחרי ההרצה רואים לאילו דגמים הרובוט באמת הגיע. בלשונית "מקצה" רואים את הזמן הכולל (2:30), את אסימוני הדיוק ואת המשימות שאף ריצה לא מכסה.
- העבודה נשמרת בדפדפן של כל ילד. כדי להעביר עבודה למחשב אחר משתמשים ב"ייצוא/ייבוא" בלשונית "זירה".

---

## GearsBot: תלת־ממד ופיזיקה (קוד בגרסת EV3, צריך להמיר)

### [🟥 שולחן BIOGLOW · התחלה משמאל](https://gears.aposteriori.com.sg/index.html?worldJSON=https%3A%2F%2Fraw.githubusercontent.com%2Fkelleritay%2Feliyhaoo-anavim%2Fmain%2FBIOGLOW_world_left.json&robotJSON=https%3A%2F%2Fraw.githubusercontent.com%2Fkelleritay%2Feliyhaoo-anavim%2Fmain%2FBIOGLOW_robot_SPIKE.json)

### [🟦 שולחן BIOGLOW · התחלה מימין](https://gears.aposteriori.com.sg/index.html?worldJSON=https%3A%2F%2Fraw.githubusercontent.com%2Fkelleritay%2Feliyhaoo-anavim%2Fmain%2FBIOGLOW_world_right.json&robotJSON=https%3A%2F%2Fraw.githubusercontent.com%2Fkelleritay%2Feliyhaoo-anavim%2Fmain%2FBIOGLOW_robot_SPIKE.json)

הקישור טוען לבד את השטיח, את הקירות, טיימר של 2:30 ואת הרובוט שלנו. אחר כך:
1. נכנסים ללשונית **Python** ומדביקים את תוכנית הפתיחה שמופיעה כאן למטה. בפינה של הקוד יש כפתור העתקה.
2. נכנסים ללשונית **Simulator** ולוחצים ▶

## 🤖 הרובוט
| חלק | פורט |
|---|---|
| גלגל שמאל / ימין | `Port.A` / `Port.B` |
| זרועות | `Port.C`, `Port.D` |
| חיישן צבע שמאל / ימין (בחזית, כ-11.5 ס"מ לפני ציר הגלגלים) | `Port.S1` / `Port.S2` |
| ג'ירו | `Port.S3` |
| חיישן מרחק | `Port.S4` |

גלגל 5.6 ס"מ, מרחק בין גלגלים 11.2 ס"מ, כמו בסיס SPIKE.

## 📋 תוכנית פתיחה
```python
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
```

## 🔁 מעבר מקוד ה-SPIKE שלנו לקוד ב-GearsBot
GearsBot מריץ את גרסת ה-EV3 של Pybricks. התנועה כמעט זהה:

| ברובוט האמיתי (SPIKE) | ב-GearsBot |
|---|---|
| `from pybricks.hubs import PrimeHub` | `from pybricks.hubs import EV3Brick` |
| `from pybricks.pupdevices import ...` | `from pybricks.ev3devices import Motor, ColorSensor, GyroSensor` |
| `ColorSensor(Port.E)` | `ColorSensor(Port.S1)` |
| `hub.imu.heading()` | `gyro.angle()` |
| `drive_base.use_gyro(True)` | לא קיים. משתמשים ב-`gyro_turn` וב-`gyro_straight` מתוכנית הפתיחה |
| `settings(straight_speed=400)` | חובה לתת את כל 4 הערכים: `settings(400, 600, 120, 400)` |
| `curve`, `arc`, `wait=False`, `multitask` | לא נתמכים |

## 💡 טיפים
- **`turn()` רגיל לא מדויק ב-GearsBot.** עדיף להשתמש ב-`gyro_turn`.
- **בשטיח יש הרבה יער כהה.** לכן `drive_to_black` עוצר רק אחרי 5 קריאות כהות ברצף.
- **אין דגמי משימה בסימולטור, רק השטיח.** נגיעה בדגמים בודקים על הלוח האמיתי.
- **לא נשמר אוטומטית.** בסוף כל עבודה שומרים את הקוד: File ← Save to your computer.

## קבצים
- `BIOGLOW_world_left.json` / `BIOGLOW_world_right.json`: העולם (תמונת השטיח בתוך הקובץ)
- `BIOGLOW_robot_SPIKE.json`: הרובוט
- `BIOGLOW_gears_start.py`: תוכנית הפתיחה

כדי לטעון ידנית: ב-Worlds בוחרים Load from file, וב-Robot בוחרים Load from file.
