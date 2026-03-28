import turtle
turtle.Screen().bgcolor("blue")
turtle.Screen().setup(400, 400)
pen=turtle.Turtle()
size = 0
while True:
    for i in range(3):
        pen.forward(size)
        pen.left(120)
        size+=4