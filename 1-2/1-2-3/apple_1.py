#   a123_apple_1.py
import turtle as trtl
import numpy as np
import random

#-----setup-----
apple_image = "apple.gif" # Store the file name of your shape

wn = trtl.Screen()
wn.setup(width=1.0, height=1.0)
wn.addshape(apple_image) # Make the screen aware of the new file

ground_height = -350
wn.tracer(False)
fall_time = 700

num_of_apples = 10

letters = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m",]

#-----functions-----
# given a turtle, set that turtle to be shaped by the image file

class Apple:
    def __init__(self, Text="", index_num=0):
        self.letter = Text.upper()
        self.text_obj = None
        self.apple = trtl.Turtle()
        self.text = trtl.Turtle()
        self.i=index_num
    def draw_apple(self):
        self.apple.penup()
        self.text.penup()
        self.apple.shape(apple_image)
        self.text.goto(self.apple.xcor(), self.apple.ycor()-30)
        self.text.write(self.letter, align="center", font=("Arial", 30, "normal"))
        #screen.update()
    def drop(self):
        self.text.clear()
        wn.tracer(True)
        temp = self.apple.xcor()
        temp2 = self.apple.ycor()
        while self.apple.ycor() > ground_height:
            #self.apple.speed(0)
            self.apple.setx(temp)
            self.apple.sety((-temp**2 + 2*100*temp)*(1/50)+temp2)
            trtl.delay(10)
            temp += 5
        self.apple.hideturtle()
        #wn.tracer(False)
        ind = fruits.index(self)
        del fruits[ind]


#-----function calls-----
fruits = []
screen = trtl.Screen()
existing_letters = letters
for i in range(num_of_apples):
    letter = random.randint(0, len(existing_letters)-1)
    fruits.append(Apple(existing_letters[letter], i))
    del existing_letters[letter]
    fruits[i].apple.goto(random.randint(-100, 100), random.randint(-100, 100))
    fruits[i].draw_apple()

for fruit in fruits:
    trtl.onkeypress(fruit.drop, fruit.letter.lower())
print(len(fruits))
screen.update()
screen.listen()
wn.mainloop()