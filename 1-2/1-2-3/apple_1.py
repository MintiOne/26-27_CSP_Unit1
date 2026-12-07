#   a123_apple_1.py
import turtle as trtl
import numpy as np

#-----setup-----
apple_image = "apple.gif" # Store the file name of your shape

wn = trtl.Screen()
wn.setup(width=1.0, height=1.0)
wn.addshape(apple_image) # Make the screen aware of the new file

apple = trtl.Turtle()

#-----functions-----
# given a turtle, set that turtle to be shaped by the image file

class Apple:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.STATE = "suspended"
        self.hitbox = 10
        self.weight = 5
        self.gravity = 9.8
    def draw_apple(self, active_apple):
        active_apple.shape(apple_image)
        wn.update()
    def drop(self):
        self.STATE = "falling"

#-----function calls-----
fruit = Apple()

fruit.draw_apple(apple)
trtl.onkeypress(fruit.drop, "a")

screen = trtl.Screen()
screen.listen()

wn.mainloop()