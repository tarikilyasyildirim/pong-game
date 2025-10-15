from turtle import Screen, done
from paddle import Paddle
from ball import Ball
import time
from scoreboard import Scoreboard

screen = Screen()
screen.tracer(0)
screen.setup(width=1000, height=600)
screen.bgcolor("black")
screen.title("PONG GAME")

r_paddle = Paddle((470,0))
l_paddle = Paddle((-480,0))
ball = Ball()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(r_paddle.go_up,"Up")
screen.onkey(r_paddle.go_down,"Down")
screen.onkey(l_paddle.go_up,"w")
screen.onkey(l_paddle.go_down,"s")


game_is_on = True

while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()
    if ball.ycor() >= 290 or ball.ycor() <= -290:
        ball.bounce_y()
    if ball.distance(r_paddle) < 50 and ball.xcor() > 450 or ball.distance(l_paddle) < 50 and ball.xcor() < -450:
        ball.bounce_x()
    if ball.xcor() >=480:
        ball.reset_position()
        scoreboard.l_point()
        scoreboard.update_score()
    if ball.xcor() <= -480:
        ball.reset_position()
        scoreboard.r_point()
        scoreboard.update_score()
done()