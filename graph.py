import turtle
import math
import random

t1 = turtle.Turtle()
wn = turtle.Screen()
wn.bgcolor("black")
t1.color("white")
t1.speed(0)

t2 = turtle.Turtle()
t2.color("blue")
t2.pensize(3)
t1.speed(0)

turtle.tracer(0)

x = -300

y1 = -300
y2 = -300

ratio = 10

clear_status1 = 0
clear_status2 = 0

for i in range(4):
    t1.fd(300)
    t1.bk(300)
    t1.rt(90)

t1.pensize(3)

t1.color("red")
t1.up()
t1.goto(-300, -300)
t1.down()

t2.up()
t2.goto(-300, -300)
t2.down()

while True:
    # print(f"x = {x}, y = {y}")

    x += 0.01

    try:
        y1 = (x**2)
        y2 = 1.1**x

    except ValueError:
        x = 0

    if y1 >= -300:
        if clear_status1 == 0:
            clear_status1 += 1
            t1.up()

        t1.goto(x*ratio, y1*ratio)
        t1.down()

    if y2 >= -300:
        if clear_status2 == 0:
            clear_status2 += 1
            t2.up()

        t2.goto(x*ratio, y2*ratio)
        t2.down()

    if x>= 300:
        print('ok')
        break

turtle.update()
turtle.done()