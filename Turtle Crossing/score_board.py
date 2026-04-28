from turtle import Turtle

class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.level=0
        self.penup()
    def update_level(self):
        self.clear()
        self.level+=1
        self.goto(300,-400)
        self.write(self.level,align="center" , font=("Courier" , 80 ,"normal"))

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align="center", font=("Courier", 40, "bold"))