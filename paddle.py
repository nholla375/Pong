from turtle import Turtle

class Paddle(Turtle):
    def __init__(self, position):
        super().__init__("square")
        # Basic paddle init:
        self.speed("fastest")
        self.penup()
        self.color("white")
        self.setposition(position)
        # Flips paddle orientation so forward = up and backward = down
        self.setheading(90)
        self.shapesize(stretch_wid=1, stretch_len=5)

    def up(self):
        if self.ycor() < 250:
            self.forward(20)

    def down(self):
        if self.ycor() > -250:
            self.backward(20)






