# import turtles
import turtle as trtl
wn = trtl.Screen()
wn.bgcolor("pink")

#create instructions at the top of the page
font_setup = ("Arial", 20, "normal")
instruction = trtl.Turtle()
instruction.hideturtle()
instruction.penup()
instruction.goto(0, 300)
instruction.write("Click the Present 5 Times", font=font_setup, align="center")

# create present
present = trtl.Turtle()
present_image = "unnamed.gif"
wn.addshape(present_image)
present.shape(present_image)

#create an onclick function to make the present shake

#create click count
click_count = 0
def present_clicked(x,y):
    present.speed(20)
    present.penup()
    present.forward(10)
    global click_count
    click_count += 1
    for i in range (10):
        present.right(180)
        present.forward(20)
        present.goto(0,0)
    if click_count == 5:
        #clear the text on top
        instruction.clear()
        present.speed(5)
        present_image = "explosion.gif"
        wn.addshape(present_image)
        present.shape(present_image)
        for i in range (3):
            present.right(180)
            present.forward(20)
            present.goto(0,0)

        present.hideturtle()
        #create "happy"
        #letter h
        sign = trtl.Turtle()
        sign.hideturtle()
        sign.penup()
        sign.goto(-200,200)
        sign_image = "H.gif"
        wn.addshape(sign_image)
        sign.shape(sign_image)
        sign.showturtle()
        sign.stamp()
        #letter a
        sign.hideturtle()
        sign.penup()
        sign.goto(-100,200)
        sign_image = "A.gif"
        wn.addshape(sign_image)
        sign.shape(sign_image)
        sign.showturtle()
        sign.stamp()
        #letter p
        sign.hideturtle()
        sign.penup()
        sign.goto(0,200)
        sign_image = "P.gif"
        wn.addshape(sign_image)
        sign.shape(sign_image)
        sign.showturtle()
        sign.stamp()
        #2nd letter p
        sign.hideturtle()
        sign.penup()
        sign.goto(100,200)
        sign.showturtle()
        sign.stamp()
        #letter y
        sign.hideturtle()
        sign.penup()
        sign.goto(200,200)
        sign_image = "Y.gif"
        wn.addshape(sign_image)
        sign.shape(sign_image)
        sign.showturtle()
        sign.stamp()
        #Create "Bday"
        #letter b
        sign.hideturtle()
        sign.penup()
        sign.goto(-150,0)
        sign_image = "B.gif"
        wn.addshape(sign_image)
        sign.shape(sign_image)
        sign.showturtle()
        sign.stamp()
        #letter d
        sign.hideturtle()
        sign.penup()
        sign.goto(-50,7)
        sign_image = "D.gif"
        wn.addshape(sign_image)
        sign.shape(sign_image)
        sign.showturtle()
        sign.stamp()
        #2nd A letter
        sign.hideturtle()
        sign.penup()
        sign.goto(50,0)
        sign_image = "A_2.gif"
        wn.addshape(sign_image)
        sign.shape(sign_image)
        sign.showturtle()
        sign.stamp()
        #2nd y letter
        sign.hideturtle()
        sign.penup()
        sign.goto(150,0)
        sign_image = "Y_2.gif"
        wn.addshape(sign_image)
        sign.shape(sign_image)
        sign.showturtle()
        sign.stamp()
        # add confetti to left side
        confetti = trtl.Turtle()
        confetti.speed(40)
        confetti.hideturtle()
        confetti.penup()
        confetti_image = "confetti_left.gif"
        wn.addshape(confetti_image)
        confetti.shape(confetti_image)
        confetti.goto(-300,-300)
        confetti.showturtle()
        confetti.stamp()
        # add confetti to right side
        confetti.hideturtle()
        confetti.penup()
        confetti_image = "confetti_right.gif"
        wn.addshape(confetti_image)
        confetti.shape(confetti_image)
        confetti.goto(300,-300)
        confetti.showturtle()
        confetti.stamp()
        #add ballons to both sides and make them float up and down

        #create left balloon
        balloon_left = trtl.Turtle()
        balloon_left.hideturtle()
        balloon_left.speed(20)
        balloon1_image = "balloon_1.gif"
        wn.addshape(balloon1_image)
        balloon_left.shape(balloon1_image)
        balloon_left.penup()
        balloon_left.goto(-350,0)
        balloon_left.showturtle()
        balloon_left.setheading(90)

        # create right balloon
        balloon_right = trtl.Turtle()
        balloon_right.hideturtle()
        balloon_right.speed(20)
        balloon2_image = "balloon_2.gif"
        wn.addshape(balloon2_image)
        balloon_right.shape(balloon2_image)
        balloon_right.penup()
        balloon_right.goto(350,0)
        balloon_right.showturtle()
        balloon_right.setheading(90)
        for i in range (30):
            balloon_left.forward(200)
            balloon_right.forward(200)
            balloon_left.speed(10)
            balloon_right.speed(10)
            balloon_left.right(180)
            balloon_right.right(180)
            balloon_left.speed(1)
            balloon_right.speed(1)



       

#event
present.onclick(present_clicked)


wn.mainloop()