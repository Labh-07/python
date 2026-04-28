import random

SCREEN_HEIGHT = 800
SCREEN_WIDTH=1000
CRASH_DISTANCE = 30
TOP_BOUNDARY = SCREEN_HEIGHT/2 - 10

class GameController:
    def __init__(self,car_manager,player,screen,score_board):
        self.car_manager=car_manager
        self.player=player
        self.screen=screen
        self.scoreBoard=score_board
        self.rand_colors =["red","green","blue","yellow","black","orange","pink"]
        self.screen.onkeypress(player.move, "w")
        self.scoreBoard.update_level()


    def update(self):
        self.car_manager.spawn_car(x=SCREEN_WIDTH/2, y = random.randint(-(int(SCREEN_HEIGHT / 2 - 50)),int(SCREEN_HEIGHT / 2 - 50)) ,color=random.choice(self.rand_colors))
        self.car_manager.move_cars()
        if self.detect_car_crash():
            self.scoreBoard.game_over()
            return False
        if self.player.ycor() > TOP_BOUNDARY :
            self.update_level()
        return True

    def update_level(self):
        self.player.reset()
        self.scoreBoard.update_level()
        self.car_manager.car_speed = self.car_manager.car_speed+1
        self.car_manager.spawn_rate += self.car_manager.spawn_rate+1

    def detect_car_crash(self):
        cars = self.car_manager.get_cars()
        for car in cars:
            if self.player.distance(car) < CRASH_DISTANCE:
                return True

        return False