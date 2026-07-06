from turtle import Turtle,Screen
import time
import random
from announcmet import announcement
decl=announcement()
screen=Screen()
screen.setup(800,500)
yaxes=[200,80,-80,-200]
cars=[]
userinput=screen.textinput("Input prompt!","Enter your choice :")
cars_name=['green','red','black','blue']
for i in range(0,4):
    screen.addshape(f'Car racing/car{i+1}.gif')
    turtle=Turtle()
    turtle.name=cars_name[i]
    turtle.penup()
    turtle.shape(f'Car racing/car{i+1}.gif')
    turtle.goto(-320,yaxes[i])
    cars.append(turtle)

while True:
    car=random.choice(cars)
    if car.xcor() >=320:
        if userinput==car.name:
            decl.winner(string="You Won",name=car.name)
            break
        else:
            decl.winner(string="You Won",name=car.name)
            break
    car.forward(10)


screen.exitonclick()