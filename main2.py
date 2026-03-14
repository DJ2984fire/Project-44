import turtle
t = turtle.Turtle()
t.speed(1)
sides = 6

length = 100
angle = 360 / sides

for i in range(sides):
    t.forward(length)
    t.right(angle)

turtle.done()