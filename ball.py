from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.x_move = 10
        self.y_move = 10
        self.move_speed = 0.1

    def move(self):
        """Start ball movement."""
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def bounce_y(self):
        """Reverse ball Y trajectory."""
        self.y_move *= -1

    def bounce_x(self):
        """Reverse ball X trajectory."""
        self.x_move *= -1

    def reset_ball(self):
        """Reset ball to home/default position and reset speed movement."""
        self.home()
        self.move_speed = 0.1
        self.bounce_x()