import turtle
import time
import random

# Screen size
WIDTH, HEIGHT = 700, 500
# colours of the turtle
Colors = ["red", "green", "blue", "orange", "yellow", "black", "cyan", "purple", "pink", "brown"]


# Number of turtle in race
def get_number_of_racers():
    while True:
        racers = (input("Enter the number of racers(2-10): "))
        if racers.isdigit():
            racers = int(racers)
            if racers>=2 and racers<=10:
                return racers
            else:
                print("Racers size not in limits")
                continue
        else:
            print("Enter a numeric value!! ")
            continue

# defining screen
def init_turtle():
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title("Turtle Racing...")

# creating turtles
def create_turtle(new_color):
    racing_turtle = []
    y = 500/(len(new_color)+1)
    num = -(len(new_color)+1)/2
    for i,color in enumerate(new_color):
        racer = turtle.Turtle()
        racer.shape("turtle")
        racer.color(color)
        
        racer.penup()
        racer.setpos(-(WIDTH//2)+40 ,y + num*y)
        num+=1
        racer.pendown()

        racer.speed(3)
        racing_turtle.append(racer)

    # wining line
    line = turtle.Turtle()
    line.hideturtle()
    line.speed(0)
    line.penup()
    line.setpos(WIDTH//2 - 40, HEIGHT//2)
    line.pendown()
    line.setpos(WIDTH//2 - 40, -(HEIGHT//2))

    return racing_turtle

# racing turtles
def race(new_color):
    racing_turtle = create_turtle(new_color)
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.penup()
    pen.setpos(0, 0)

    for i in ["3", "2", "1", "GO!"]:
        pen.clear()
        pen.write(i, align="center", font=("Arial", 24, "bold"))
        time.sleep(1)

    pen.clear()
    while True:
        for racer in racing_turtle:
            distance = random.randint(1,20)
            racer.forward(distance)

            x, y = racer.pos()
            if x >= WIDTH//2 - 40:
                racer.right(720)
                return new_color[racing_turtle.index(racer)]

# Program starts
print("!!! Welcome to the turtle race !!!")
racers = get_number_of_racers()
init_turtle()

# shuffling the colour list for a randamize order of colours
random.shuffle(Colors)
new_color = Colors[:racers]
winner = race(new_color)
time.sleep(2)
# printing winner
print(f"THE WINNER OF THE TURTLE RACE IS : {winner.upper()}")




