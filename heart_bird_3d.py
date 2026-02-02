import turtle
import math
import time

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Heart to Bird 3D Motion")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.color("red")
t.width(2)

# ❤️ Heart Shape
def draw_heart(size):
    t.begin_fill()
    t.left(140)
    t.forward(size)

    for _ in range(200):
        t.right(1)
        t.forward(size * 0.01)

    t.left(120)

    for _ in range(200):
        t.right(1)
        t.forward(size * 0.01)

    t.forward(size)
    t.end_fill()

# 🕊️ Bird Shape
def draw_bird(scale):
    t.color("white")
    t.begin_fill()
    t.circle(scale, 60)
    t.left(120)
    t.circle(scale, 60)
    t.end_fill()

# ❤️ Draw Heart
t.penup()
t.goto(0, -40)
t.pendown()
draw_heart(150)

# ⏳ Small pause
time.sleep(1)

# 🕊️ 3D Motion Bird Animation
t.penup()
t.goto(0, 30)

angle = 0
for i in range(120):
    t.clear()
    
    # redraw heart (background)
    t.color("red")
    t.goto(0, -40)
    t.setheading(0)
    t.pendown()
    draw_heart(150)
    t.penup()

    # bird motion
    x = 60 * math.cos(math.radians(angle))
    y = 20 * math.sin(math.radians(angle))
    scale = 20 + 10 * math.sin(math.radians(angle))  # depth illusion

    t.goto(x, y + 30)
    t.setheading(angle)
    draw_bird(scale)

    angle += 6
    time.sleep(0.05)

turtle.done()
