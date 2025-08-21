import turtle
import time
import random


parts = []

score = 0
high_score = 0


scoring = turtle.Turtle()
scoring.color("white")
scoring.shape("square")
scoring.speed(0)
scoring.hideturtle()
scoring.penup()
scoring.goto(-10,250)
scoring.write("SCORE =   HIGH SCORE =" ,align="center",font=("courier",24,"normal"))



# window screen:
win = turtle.Screen()
win.setup(width=600,height=600)
win.bgcolor("black")
win.tracer(0)
win.title("SNAKE GAME")


# snake head:

head = turtle.Turtle()
head.shape("square")
head.color("white")
head.speed(0)
head.penup()
head.goto(0,0)
head.direction = "stop"


# snake food:

food = turtle.Turtle()
food.color("red")
food.shape("square")
food.penup()
food.goto(180,0)






def go_up():
    if head.direction != "down":
        head.direction = "up"


def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"





def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)

    
    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)

    
    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)
    

    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)


def food_collision():
    global score , high_score


    if head.distance(food) < 20:
        x = random.randint(-290,290)
        y = random.randint(-290,290)
        food.goto(x,y)


        new_parts = turtle.Turtle()
        new_parts.shape("square")
        new_parts.color("grey")
        new_parts.penup()
        parts.append(new_parts)

        score += 10

    if score > high_score:
        high_score = score
    scoring.clear()
    scoring.write("SCORE = {} HIGH SCORE = {}".format(score,high_score),align="center",font=("courier",24,"normal"))



def snake_movement():

    for i in range(len(parts)-1,0,-1):
        x = parts[i-1].xcor()
        y = parts[i-1].ycor()
        parts[i].goto(x,y)

    if len(parts) > 0:
        x = head.xcor()
        y = head.ycor()
        parts[0].goto(x,y)







def wall_colllision():
    global score

    if head.xcor() < -290 or head.xcor() > 290 or head.ycor() < -290 or head.ycor() > 290:


        time.sleep(1.5)
        head.goto(0,0)
        head.direction == "stop"

        for strike in parts:
            strike.goto(1000,1000)
        parts.clear()

        score = 0
        scoring.clear()
        scoring.write("SCORE = {} HIGH SCORE = {}".format(score,high_score),align="center",font=("courier",24,"normal"))



def collision_itself():
    global score
    for strike in parts:
        if strike.distance(head) < 20:

            time.sleep(1.5)
            head.goto(0,0)
            head.direction = "stop"
         

            for strike in parts:
                strike.goto(1000,1000)
            parts.clear()

            score = 0
            scoring.clear()
            scoring.write("SCORE = {} HIGH SCORE = {}".format(score,high_score),align="center",font=("courier",24,"normal"))








win.listen()

win.onkeypress(go_up,"Up")
win.onkeypress(go_down,"Down")
win.onkeypress(go_left,"Left")
win.onkeypress(go_right,"Right")






# main loop
while True:
    # window updation
    win.update()

    # collisions

    food_collision()
    wall_colllision()
    collision_itself()


    # movements
    snake_movement()
    move()
    

    time.sleep(0.1)


win.mainloop()