from turtle import Turtle

MOVE_DISTANCE = 20
HOME_POS = (0, -250)

class Paddle(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.turtlesize(stretch_len=5)
        self.penup()
        self.goto(HOME_POS)

    def right(self):
        """Move paddle to right."""
        self.forward(MOVE_DISTANCE)

    def left(self):
        """Move paddle to left."""
        self.backward(MOVE_DISTANCE)

    def reset_position(self):
        """Reset paddle position to home/default."""
        self.goto(HOME_POS)