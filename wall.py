from brick import Brick

class Wall:
    def __init__(self, rows=5, cols=11, start_y=250,
                 brick_width=60, brick_height=20, gap=10,
                 colors=("red", "orange", "yellow", "green", "blue")):
        """Create a wall of bricks and store them in self.bricks"""
        self.rows = rows
        self.cols = cols
        self.start_y = start_y
        self.brick_width = brick_width
        self.brick_height = brick_height
        self.gap = gap
        self.colors = colors

        self.bricks = []
        self._build_wall()

    def _build_wall(self):
        """Internal helper to build the wall."""
        self.bricks.clear()

        wall_width = self.cols * self.brick_width + (self.cols - 1) * self.gap
        start_x = -wall_width // 2

        for row in range(self.rows):
            y = self.start_y - (row * (self.brick_height + self.gap))
            color = self.colors[row % len(self.colors)]
            for col in range(self.cols):
                x = start_x + col * (self.brick_width + self.gap)
                brick = Brick((x, y), color=color)
                self.bricks.append(brick)

    def remove_brick(self, brick):
        """Hide and remove a brick when it's hit"""
        if brick in self.bricks:
            brick.hideturtle()
            self.bricks.remove(brick)

    def reset_wall(self):
        """Clear all bricks and rebuild"""
        for brick in self.bricks:
            brick.hideturtle()
        self._build_wall()

    def check_collision(self, ball):
        """Check if ball collides with any brick.
        Returns the brick if collision detected, else None."""
        half_width = self.brick_width // 2
        half_height = self.brick_height // 2

        for brick in self.bricks:
            if (brick.xcor() - half_width <= ball.xcor() <= brick.xcor() + half_width and
                brick.ycor() - half_height <= ball.ycor() <= brick.ycor() + half_height):
                return brick
        return None
