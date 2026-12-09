#   a123_apple_1.py
import turtle as trtl
import numpy as np

#-----setup-----
apple_image = "apple.gif" # Store the file name of your shape

wn = trtl.Screen()
wn.setup(width=1.0, height=1.0)
wn.addshape(apple_image) # Make the screen aware of the new file

ground_height = -350

apple = trtl.Turtle()
text = trtl.Turtle()
trtl.tracer(0)

fall_time = 700

#-----functions-----
# given a turtle, set that turtle to be shaped by the image file

class Apple:
    def __init__(self, Text=""):
        self.text = Text
        self.text_obj = None
    def draw_apple(self):
        apple.penup()
        text.penup()
        apple.shape(apple_image)
        text.write(self.text)
        screen.update()
    def drop(self):
        text.clear()
        for x in range(fall_time):
            text.clear()
            apple.sety(apple.ycor()+ground_height/fall_time)
            text.sety(apple.ycor())
            text.write(self.text)
            screen.update()
            trtl.delay(1)


#-----function calls-----
fruit = Apple("A")
screen = trtl.Screen()

fruit.draw_apple()
trtl.onkeypress(fruit.drop, "a")

screen.listen()
wn.mainloop()