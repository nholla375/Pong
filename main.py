from turtle import Screen
from paddle import Paddle
from ball import Ball
import time
from scoreboard import ScoreBoard

# Create Screen:
screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong")
screen.tracer(0)

right_paddle = Paddle((350, 0))
left_paddle = Paddle((-350,0))
ball = Ball()
score = ScoreBoard()

screen.listen()
# Right paddle controls:
screen.onkeypress(right_paddle.up, "Up")
screen.onkeypress(right_paddle.down, "Down")

# Left paddle controls:
screen.onkeypress(left_paddle.up, "w")
screen.onkeypress(left_paddle.down, "s")

game_active = True
while game_active:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    if -285 > ball.ycor() or ball.ycor() > 285: # detect collision w/ wall
        ball.bounce('y')

    # Detect collision w/ paddle:
    if ball.xcor() > 325 and ball.distance(right_paddle) < 50 or ball.xcor() < -325 and ball.distance(left_paddle) < 50:
        ball.bounce('x')
        ball.move()


    # Detect when right paddle misses:
    if ball.xcor() > 380:
        score.l_score += 1
        ball.reset_position()
        score.update_score()

    # Detect when left paddle misses:
    if ball.xcor() < -380:
        score.r_score += 1
        ball.reset_position()
        score.update_score()






screen.exitonclick()