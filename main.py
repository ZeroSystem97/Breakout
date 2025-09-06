from turtle import Screen
from paddle import Paddle
from ball import Ball
from wall import Wall
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Breakout")
screen.tracer(0)

paddle = Paddle()
ball = Ball()
wall = Wall()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(paddle.right, "Right")
screen.onkey(paddle.left, "Left")

game_on = True
while game_on:
    if len(wall.bricks) > 0:
        time.sleep(ball.move_speed)
        screen.update()
        ball.move()

        # detect collision wit upper wall
        if ball.ycor() > 280:
            ball.bounce_y()

        # detect collision with side walls
        if ball.xcor() > 380 or ball.xcor() < -380:
            ball.bounce_x()

        # detect collision with paddle
        if ball.distance(paddle) < 50 and ball.ycor() < -220:
            ball.bounce_y()

        # detect if ball is out of bounds
        if ball.ycor() < -280:
            time.sleep(ball.move_speed)
            ball.reset_ball()
            scoreboard.reset_score()
            paddle.reset_position()
            wall.reset_wall()

        # Check collision with bricks
        brick_hit = wall.check_collision(ball)
        if brick_hit:
            ball.bounce_y()
            wall.remove_brick(brick_hit)
            scoreboard.increase_score()
    else:
        print("Game passed.")
        break

screen.exitonclick()