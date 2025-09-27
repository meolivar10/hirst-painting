import turtle as t
from random import choice

color_list = [(222, 232, 226), (208, 160, 82), (54, 89, 131), (146, 91, 40), (140, 26, 48), (222, 206, 108), (132, 177, 203), (158, 45, 83), (47, 55, 103), (167, 160, 38), (128, 189, 143), (84, 20, 44), (36, 42, 70), (187, 93, 105), (187, 139, 170), (84, 123, 181), (59, 39, 31), (78, 153, 165), (88, 157, 91), (195, 79, 72), (45, 74, 78), (161, 202, 220), (80, 73, 44), (57, 131, 121), (218, 176, 188), (220, 183, 166), (166, 207, 165), (179, 188, 211), (149, 37, 35), (46, 73, 71), (45, 65, 62)]

# 10 x 10 painting
# dot size is 20 and 50 spaces.

turtle = t.Turtle()
turtle.hideturtle()
turtle.speed("fastest")
t.colormode(255)
screen = t.Screen()
spaces = 50.00
dimension = 50
y_axis = -500.00
x_axis = -800.00

turtle.penup()
turtle.setposition(x_axis, y_axis)
for _ in range(dimension):

    for _ in range(dimension):
        turtle.dot(20, choice(color_list))
        turtle.penup()
        turtle.forward(spaces)

    y_axis += spaces
    turtle.setposition(x_axis, y_axis)
    print(turtle.position())

screen.exitonclick()
