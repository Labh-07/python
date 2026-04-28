from turtle import Turtle

SCREEN_HEIGHT = 800
SCREEN_WIDTH=1000

STARTING_POSITION = (0,-(SCREEN_HEIGHT/2-20))
MOVE_DISTANCE = 5

class Player(Turtle) :
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.color("black")
        self.setheading(90)
        self.penup()
        self.speed("fastest")
        self.goto(STARTING_POSITION)
        self.setheading(90)

    def move(self):
        self.forward(MOVE_DISTANCE)

    def reset(self):
        self.goto(STARTING_POSITION)