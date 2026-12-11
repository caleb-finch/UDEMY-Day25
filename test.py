import pandas
import turtle

data = pandas.read_csv("50_states.csv")
screen = turtle.Screen()
screen.title("U.S.States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

# data = pandas.read_csv("Squirrel_Data.csv")
states = data["state"].to_list()
# x_cor = data["x"].to_list()
# y_cor = data["y"].to_list()

# state_data = data[data.state == "Montana"]
# print(state_data.x)
# print(states)
# print(x_cor)
# print(y_cor)
correct_states = []

# if row['id'] == '102':
#             # Manipulate the data
#             row['status'] = 'Active'
#             row['score'] = str(int(row['score']) + 10)  # Remember CSV values are strings
#         updated_rows.append(row)

# input = "Montana"
count = 0
game_on = True
while game_on:
    input = screen.textinput(
        title=f"{count}/50) Guess the State", prompt=f"(What's another state name?"
    ).title()
    if input in states:
        if input in correct_states:
            print("You already guessed that state. Please guess a different state.")
        else:
            t = turtle.Turtle()
            t.hideturtle()
            t.penup()
            state_series = data[data.state == input]
            t.goto(int(state_series.x.item()), int(state_series.y.item()))
            t.write(input)
            count += 1
            print("This is a state")
            correct_states.append(input)

    else:
        print("Not a state. Please try again")

    if count == 50:
        print("You guessed all the states!")
        game_on = False


turtle.exitonclick()
