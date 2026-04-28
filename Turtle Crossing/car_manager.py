import random
from turtle import Turtle

STRETCH_LEN=3
SCREEN_WIDTH=1000


class CarManager:
    def __init__(self):
        self.cars = []
        self.car_speed=5
        self.spawn_rate=1


    def spawn_car(self,x,y,color):
        """This function take  (x,y) starting coordinates of car and color of car , spawn a car"""
        if random.randint(1,20-self.spawn_rate) == 1 :
            car = Turtle()
            car.shape("square")
            car.color(color)
            car.penup()
            car.goto(x,y)
            car.shapesize(stretch_len=STRETCH_LEN)
            self.cars.append(car)

    def move_cars(self):
        #iteration over copy , because if you modify the same list that we iterate then it skips some elements to remove
        for car in self.cars[:]:
            car.backward(self.car_speed)
            if car.xcor() < -(SCREEN_WIDTH / 2 + 20):
                car.hideturtle()
                self.cars.remove(car)

    def get_cars(self):
        return self.cars