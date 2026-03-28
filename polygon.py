import turtle
turtle.Screen().bgcolor("blue")
turtle.Screen().setup(400, 400)
pen=turtle.Turtle()
num_sides=int(input("Enter the number of sides your shape has :"))
length= 100
angle= 360/num_sides
for i in range(num_sides):
    pen.forward(length)
    pen.right(angle)
turtle.done()