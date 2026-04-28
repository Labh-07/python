from turtle import Screen
from player import Player
import time
from car_manager import CarManager
from game_controller import GameController
from score_board import ScoreBoard

SCREEN_HEIGHT = 800
SCREEN_WIDTH=1000

screen = Screen()
screen.setup(width=SCREEN_WIDTH,height=SCREEN_HEIGHT)
screen.bgcolor("white")
screen.listen()
screen.title("Turtle Crossing")
screen.tracer(0)

player = Player()
car_manager=CarManager()
score_board = ScoreBoard()
game_control=GameController(car_manager,player,screen,score_board)


game_start =True
while game_start:
    time.sleep(0.03)
    game_start = game_control.update()
    screen.update()
screen.exitonclick()