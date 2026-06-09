import turtle
import time
import random

WIDTH = 600
HEIGHT = 600
STEP = 20
BORDER = 280
delay = 0.12

score = 0
high_score = 0
game_started = False
game_over = False

screen = turtle.Screen()
screen.title("Snake Game")
screen.bgcolor("black")
screen.setup(width=WIDTH, height=HEIGHT)
screen.tracer(0)

# Border
border = turtle.Turtle()
border.color("lime")
border.penup()
border.hideturtle()
border.goto(-BORDER, BORDER)
border.pendown()
border.pensize(3)

for _ in range(4):
    border.forward(BORDER * 2)
    border.right(90)

# Text pen
pen = turtle.Turtle()
pen.color("white")
pen.penup()
pen.hideturtle()

# Snake head
head = turtle.Turtle()
head.shape("square")
head.color("lime")
head.penup()
head.goto(0, 0)
head.direction = "stop"
head.hideturtle()

# Food
food = turtle.Turtle()
food.shape("circle")
food.color("red")
food.penup()
food.goto(100, 100)
food.hideturtle()

segments = []


def random_food_position():
    x = random.randint(-13, 13) * STEP
    y = random.randint(-13, 13) * STEP
    return x, y


def show_menu():
    pen.clear()

    head.hideturtle()
    food.hideturtle()

    pen.goto(0, 90)
    pen.write("SNAKE GAME", align="center", font=("Arial", 36, "bold"))

    pen.goto(0, 30)
    pen.write("Press SPACE to Start", align="center", font=("Arial", 20, "normal"))

    pen.goto(0, -10)
    pen.write("Use Arrow Keys to Move", align="center", font=("Arial", 16, "normal"))


def update_score():
    pen.clear()
    pen.goto(0, 290)
    pen.write(
        f"Score: {score}   High Score: {high_score}",
        align="center",
        font=("Arial", 18, "normal")
    )


def reset_game():
    global score

    score = 0
    head.goto(0, 0)
    head.direction = "stop"
    head.showturtle()

    food.goto(random_food_position())
    food.showturtle()

    for segment in segments:
        segment.goto(1000, 1000)

    segments.clear()


def start_game():
    global game_started, game_over

    reset_game()
    game_started = True
    game_over = False
    update_score()


def end_game():
    global game_started, game_over, high_score

    game_started = False
    game_over = True

    if score > high_score:
        high_score = score

    for segment in segments:
        segment.goto(1000, 1000)

    segments.clear()
    head.hideturtle()
    food.hideturtle()

    pen.clear()
    pen.goto(0, 60)
    pen.write("GAME OVER", align="center", font=("Arial", 36, "bold"))

    pen.goto(0, 10)
    pen.write(f"Score: {score}", align="center", font=("Arial", 20, "normal"))

    pen.goto(0, -40)
    pen.write("Press SPACE to Restart", align="center", font=("Arial", 18, "normal"))


def go_up():
    if game_started and head.direction != "down":
        head.direction = "up"


def go_down():
    if game_started and head.direction != "up":
        head.direction = "down"


def go_left():
    if game_started and head.direction != "right":
        head.direction = "left"


def go_right():
    if game_started and head.direction != "left":
        head.direction = "right"


def move():
    if head.direction == "up":
        head.sety(head.ycor() + STEP)
    elif head.direction == "down":
        head.sety(head.ycor() - STEP)
    elif head.direction == "left":
        head.setx(head.xcor() - STEP)
    elif head.direction == "right":
        head.setx(head.xcor() + STEP)


screen.listen()
screen.onkeypress(start_game, "space")
screen.onkeypress(go_up, "Up")
screen.onkeypress(go_down, "Down")
screen.onkeypress(go_left, "Left")
screen.onkeypress(go_right, "Right")

show_menu()

while True:
    screen.update()

    if game_started:
        if (
            head.xcor() >= BORDER
            or head.xcor() <= -BORDER
            or head.ycor() >= BORDER
            or head.ycor() <= -BORDER
        ):
            end_game()
            time.sleep(0.5)
            continue

        if head.distance(food) < 20:
            food.goto(random_food_position())

            new_segment = turtle.Turtle()
            new_segment.shape("square")
            new_segment.color("green")
            new_segment.penup()
            segments.append(new_segment)

            score += 10
            update_score()

        for i in range(len(segments) - 1, 0, -1):
            segments[i].goto(segments[i - 1].xcor(), segments[i - 1].ycor())

        if len(segments) > 0:
            segments[0].goto(head.xcor(), head.ycor())

        move()

        for segment in segments:
            if segment.distance(head) < 20:
                end_game()
                time.sleep(0.5)
                break

    time.sleep(delay)