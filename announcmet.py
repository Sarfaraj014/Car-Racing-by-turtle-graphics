from turtle import Turtle
class announcement:
    def __init__(self):
        self.turtle=Turtle()
        self.turtle.penup()
        self.turtle.color("red")
        self.turtle.hideturtle()

    def winner(self,name,string):
        self.turtle.goto(0,0)
        self.turtle.write(f"       {string},\nvehical color : {name}",align='center',font=('curier',25,'normal'))
        