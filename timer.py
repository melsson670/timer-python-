import turtle
import math
import time
from datetime import datetime


def draw_circle(radius, color, width=2):
    turtle.penup()
    turtle.goto(0, -radius)
    turtle.setheading(0)
    turtle.pendown()
    turtle.pencolor(color)
    turtle.pensize(width)
    turtle.circle(radius)


def draw_ticks(radius):
    for i in range(60):
        angle = math.radians(i * 6)
        x1 = radius * math.sin(angle)
        y1 = radius * math.cos(angle)

        if i % 5 == 0:
            inner = radius - 18
            turtle.pensize(3)
            turtle.pencolor('#00e5ff')
        else:
            inner = radius - 10
            turtle.pensize(1)
            turtle.pencolor('#666666')

        x2 = inner * math.sin(angle)
        y2 = inner * math.cos(angle)

        turtle.penup()
        turtle.goto(x1, y1)
        turtle.pendown()
        turtle.goto(x2, y2)


def draw_numbers(radius):
    turtle.pencolor('#ffffff')
    for num in range(1, 13):
        angle = math.radians(num * 30)
        x = (radius - 40) * math.sin(angle) - 8
        y = (radius - 40) * math.cos(angle) - 12
        turtle.penup()
        turtle.goto(x, y)
        turtle.write(str(num), font=('Arial', 14, 'bold'))


def draw_hand(length, angle_deg, width, color):
    # 12点方向为0度，顺时针旋转
    heading = 90 - angle_deg
    rad = math.radians(heading)

    x = length * math.cos(rad)
    y = length * math.sin(rad)

    turtle.penup()
    turtle.goto(0, 0)
    turtle.setheading(heading)
    turtle.pendown()
    turtle.pencolor(color)
    turtle.pensize(width)
    turtle.fd(length)
    turtle.penup()
    turtle.goto(0, 0)
    turtle.dot(width + 6, color)


def draw_progress_bar(seconds_passed):
    left_x = -250
    right_x = 250
    bottom_y = -330
    height = 22
    progress = seconds_passed / 86400.0

    # 外框
    turtle.penup()
    turtle.goto(left_x, bottom_y)
    turtle.setheading(0)
    turtle.pendown()
    turtle.pencolor('#00e5ff')
    turtle.pensize(2)
    for _ in range(2):
        turtle.fd(right_x - left_x)
        turtle.left(90)
        turtle.fd(height)
        turtle.left(90)

    # 进度填充
    fill_width = (right_x - left_x) * progress
    turtle.penup()
    turtle.goto(left_x, bottom_y)
    turtle.pendown()
    turtle.fillcolor('#00e5ff')
    turtle.begin_fill()
    for _ in range(2):
        turtle.fd(fill_width)
        turtle.left(90)
        turtle.fd(height)
        turtle.left(90)
    turtle.end_fill()

    # 进度百分比文字
    turtle.penup()
    turtle.goto(0, bottom_y - 30)
    turtle.pencolor('#ffffff')
    turtle.write(f'Today Progress: {progress * 100:.2f}%',
                 align='center', font=('Arial', 14, 'normal'))


def draw_datetime_text(now):
    # 日期与星期
    weekdays = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    date_str = f"{now.strftime('%Y-%m-%d')}  {weekdays[now.weekday()]}"

    turtle.penup()
    turtle.goto(0, -260)
    turtle.pencolor('#ffffff')
    turtle.write(date_str, align='center', font=('Arial', 18, 'bold'))

    # 数字时间
    time_str = now.strftime('%H:%M:%S')
    turtle.penup()
    turtle.goto(0, -295)
    turtle.pencolor('#00ff88')
    turtle.write(time_str, align='center', font=('Arial', 16, 'normal'))


def init_screen():
    turtle.setup(900, 760)
    turtle.bgcolor('#121212')
    turtle.title('Analog Clock & Day Progress - Turtle')
    turtle.hideturtle()
    turtle.tracer(0)


def main():
    init_screen()

    try:
        while True:
            turtle.clear()

            now = datetime.now()
            hour = now.hour % 12
            minute = now.minute
            second = now.second + now.microsecond / 1_000_000

            # 计算指针角度
            sec_angle = second * 6
            min_angle = (minute + second / 60.0) * 6
            hour_angle = (hour + minute / 60.0 + second / 3600.0) * 30

            # 绘制表盘
            draw_circle(220, '#00e5ff', 4)
            draw_ticks(220)
            draw_numbers(220)

            # 绘制指针
            draw_hand(110, hour_angle, 7, '#ffffff')
            draw_hand(160, min_angle, 4, '#00ff88')
            draw_hand(185, sec_angle, 2, '#ff2e63')

            # 中心圆点
            turtle.penup()
            turtle.goto(0, 0)
            turtle.dot(12, '#ffffff')

            # 绘制底部日期、时间与今日进度条
            draw_datetime_text(now)

            seconds_passed = (
                now.hour * 3600 + now.minute * 60 + now.second
                + now.microsecond / 1_000_000
            )
            draw_progress_bar(seconds_passed)

            turtle.update()
            time.sleep(0.05)

    except (turtle.Terminator, KeyboardInterrupt):
        pass


if __name__ == '__main__':
    main()