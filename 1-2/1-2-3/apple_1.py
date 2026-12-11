#   a123_apple_1.py
import turtle as trtl
import numpy as np
import random

#-----setup-----
apple_image = "apple.gif" # Store the file name of your shape

wn = trtl.Screen()
wn.setup(width=0.5, height=1.0)
wn.addshape(apple_image) # Make the screen aware of the new file

ground_height = -350
wn.tracer(False)

num_of_apples = 8

letters = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m"]

#-----functions-----
# given a turtle, set that turtle to be shaped by the image file

class Apple:
    def __init__(self, Text="", index_num=0):
        self.letter = Text.upper()
        self.text_obj = None
        self.apple = trtl.Turtle()
        self.text = trtl.Turtle()
        self.i=index_num

        self.STATE = None
        self.fall_dir = [-1, 1][random.randrange(2)]
        self.start_x = self.apple.xcor()
        self.start_y = self.apple.ycor()
        self.apple.goto(self.start_x, self.start_y)
    def draw_apple(self):
        self.apple.penup()
        self.text.penup()
        self.apple.shape(apple_image)
        self.text.goto(self.apple.xcor(), self.apple.ycor()-30)
        self.text.write(self.letter, align="center", font=("Arial", 30, "normal"))
    def drop(self):
        self.STATE = "falling"
    def update(self):
        if self.STATE == "falling":
            self.text.clear()
            self.apple.speed(0)
            self.apple.goto(self.apple.xcor()+8*self.fall_dir, (-(self.apple.xcor() - self.start_x)**2 + self.fall_dir*140*(self.apple.xcor() - self.start_x))*(1/100)+self.start_y)
            if self.apple.ycor() <= ground_height:
                self.apple.hideturtle()
                wn.tracer(False)
                wn.ontimer(regen_fruits, 200)
                ind = fruits.index(self)
                del fruits[ind]
                del self

def game_loop():
    global fruits
    wn.tracer(False)
    for fruit in fruits:
        fruit.update()
    wn.update()
    wn.ontimer(game_loop, 10)

def regen_fruits():
    if len(fruits) < num_of_apples:
        fruits.append(Apple(random.choice(letters), i))

#-----function calls-----
fruits = []
existing_letters = letters
for i in range(num_of_apples):
    letter = random.randint(0, len(existing_letters)-1)
    fruits.append(Apple(existing_letters[letter], i))
    del existing_letters[letter]
    fruits[i].apple.goto(random.randint(-300, 300), random.randint(-300, 300))
    fruits[i].start_x = fruits[i].apple.xcor()
    fruits[i].start_y = fruits[i].apple.ycor()
    fruits[i].draw_apple()

for fruit in fruits:
    trtl.onkeypress(fruit.drop, fruit.letter.lower())

wn.update()
game_loop()
wn.listen()
wn.mainloop()