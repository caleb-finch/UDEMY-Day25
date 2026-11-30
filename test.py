import pandas
import turtle

data = pandas.read_csv("50_states.csv")
#print(data.state.to_list())
# state_list = data.state.to_list()
# input = input("State: ")
# if input in state_list:
#     print("This is a state")

# else:
#     print("Not a state")


state_list = data.state.to_list()

# screen = turtle.Screen()
# screen.title("U.S.States Game")
# image = "blank_states_img.gif"
# screen.addshape(image)
# turtle.shape(image)


# USA = True
# while USA:

#input = screen.textinput(title="Guess the State", prompt="What's another state name?").title()
input = "Montana"
print(input)
print(data[data.state == input])
Montana = data[data.state == input]
print(Montana.state[0])



# turtle.exitonclick()