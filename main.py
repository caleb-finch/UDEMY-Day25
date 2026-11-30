import turtle
import pandas

screen = turtle.Screen()
screen.title("U.S.States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)



data = pandas.read_csv("50_states.csv")
#print(data.state.to_list())
state_list = data.state.to_list()

def get_input():
    input = screen.textinput(title="Guess the State", prompt="What's another state name?").title
    return input

def check_if_state(input, guessed_states_list):
    if input in state_list:
        if input in guessed_states_list:
            pass
        else:
            #SHOW STATE ON MAP
            #ADD TO SCORE
            guessed_states_list.append(input)
    else:
        pass

    

correct = 0
guessed_states_list = []
while correct != 50:
    user_input = get_input()
    check_if_state(user_input,guessed_states_list)


#HOW SHE GOT THE X, Y coord
# def get_mouse_click_coor(x,y):
#     print(x,y)

# turtle.onscreenclick(get_mouse_click_coor)


turtle.mainloop()