from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(0, 260)
        self.score = 0
        self.update()


    def update(self):
        """Update and display score."""
        self.clear()
        self.write(f"Score: {self.score}", align="center", font=("Courier", 18, "normal"))

    def increase_score(self):
        """Add points and update the display."""
        self.score += 1
        self.update()

    def reset_score(self):
        """Reset the scoreboard."""
        self.score = 0
        self.update()