import turtle

def draw_rose():
    """Draws a rose using the turtle library."""
    s = turtle.Screen()
    s.bgcolor("black")
    t = turtle.Turtle()
    t.speed(0)
    t.pencolor("red")

    for i in range(120):
        t.circle(190 - i, 90)
        t.left(90)
        t.circle(190 - i, 90)
        t.left(18)

    t.hideturtle()
    turtle.done()

if __name__ == "__main__":
    draw_rose()
