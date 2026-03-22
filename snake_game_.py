from turtle import Turtle,Screen
import time
import random

SCREEN_WIDTH = 1000
SCREEN_HEIGHT=800
SCORE=0

screen =Screen()
screen.setup(width=SCREEN_WIDTH , height=SCREEN_HEIGHT)
screen.bgcolor("black")
screen.tracer(0)
screen.listen()
is_game_on=False

#control of snake
def game_control(snake):
    def on_up():
        snake.setheading(90)
    def on_right():
        snake.setheading(0)
    def on_left():
        snake.setheading(180)
    def on_down():
        snake.setheading(270)

    screen.onkey(on_up ,"w")
    screen.onkey(on_down,"s")
    screen.onkey(on_right,"d")
    screen.onkey(on_left,"a")

snake_segments = []

#start snake (born snake) (3 segments)
def begin_snake():
    x_cor=0
    for i in range(0,3):
        snake = Turtle(shape="square")
        snake.penup()
        snake.color("white")
        snake.goto(x_cor,0)
        snake_segments.append(snake)
        x_cor -= 20

def add_sanke():
    snake = Turtle(shape="square")
    snake.penup()
    snake.color("white")
    snake.goto(snake_segments[len(snake_segments)-1].xcor(), 0)
    snake_segments.append(snake)

#connect snake segments with others
def snake_connect(_snake_segments):
    # for seg_n in range(start=len(snake_segments)-1 , end=0 , update= -1) this keyword arguments are just for the reference
    for seg_n in range(len(_snake_segments) - 1, 0, -1):
        print(seg_n)
        new_x = _snake_segments[seg_n - 1].xcor()
        new_y = _snake_segments[seg_n - 1].ycor()

        _snake_segments[seg_n].goto(new_x, new_y)

#detect wall collision :
right_edge = SCREEN_WIDTH/2
left_edge=-(SCREEN_WIDTH/2)
upper_edge=SCREEN_HEIGHT/2
lower_edge=-(SCREEN_HEIGHT/2)

def detect_collision(_snake):
    #wall detection :
    snake_x=_snake.xcor()
    snake_y=_snake.ycor()
    w,l,o =_snake.shapesize()
    #sides :
    snake_right = snake_x + 10
    snake_left = snake_x - 10
    if snake_right >=right_edge or snake_left <= left_edge :
        return True

    #uppers :
    snake_upper= snake_y + 10
    snake_lower=snake_y - 10
    if snake_upper>=upper_edge or snake_lower<=lower_edge:
        return True

    #snake itself detection :
    for i in range(1,len(snake_segments)):
        if snake_segments[i].distance(_snake)<15:
            return True
    return False


#food :
food = Turtle()
food.hideturtle()
food.penup()

screen_half_w = int(SCREEN_WIDTH/2)
screen_half_h=int(SCREEN_HEIGHT/2)
def generate_food():
    rand_x=random.randint(-screen_half_w , screen_half_w)
    rand_y=random.randint(-screen_half_h,screen_half_h)
    food.setposition(rand_x,rand_y)
    food.dot(10,"blue")
    return food

def change_food_location(rand_food):
    rand_x = random.randint(-screen_half_w, screen_half_w)
    rand_y = random.randint(-screen_half_h, screen_half_h)
    food.clear()
    food.setposition(rand_x, rand_y)
    food.dot(10, "blue")

def eat_food(snake,rand_food):
    return snake.distance(rand_food)<15

#score board :
pen = Turtle()
pen.hideturtle()
pen.penup()
pen.color("white")
style = ('Courier', 16, 'bold')

def update_score():
    global SCORE
    pen.clear()
    pen.goto(0, SCREEN_HEIGHT / 2 - 30)
    display_text = f"Score: {SCORE}"
    pen.write(display_text, font=style, align="center")

def final_msg():
    pen.goto(-10,0)
    display_text = f"Game is Over !!!"
    pen.write(display_text, font=style, align="center")
    style_x = ('Courier', 16, 'bold')
    reset_msg="Press r to restart"
    pen.goto(-7,-30)
    pen.write(reset_msg, font=style_x, align="center")


#play game :
def play_game(game_on=True):
    print("play game called")
    global SCORE
    update_score()
    rand_food = generate_food()
    game_on=True
    begin_snake()
    game_control(snake_segments[0])
    while game_on:
        screen.update()
        time.sleep(0.1)

        snake_connect(snake_segments)
        snake_segments[0].forward(20)
        is_crashed = detect_collision(snake_segments[0])
        if is_crashed:
            print("Game is Over :(")
            final_msg()
            break
        food_eaten=eat_food(snake_segments[0],rand_food)
        if food_eaten:
            SCORE+=1
            update_score()
            if SCORE % 2 ==0 :
                add_sanke()
                snake_connect(snake_segments)
            change_food_location(rand_food)

play_game(is_game_on)


def restart_game():
    global SCORE, snake_segments , food
    for seg in snake_segments:
        seg.goto(2000, 2000)
        seg.hideturtle()
    food.clear()
    snake_segments = []
    SCORE = 0

    play_game()

screen.onkey(restart_game,"r")

screen.exitonclick()
