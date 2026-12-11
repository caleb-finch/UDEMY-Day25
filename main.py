import pandas
import turtle

data = pandas.read_csv("50_states.csv")
screen = turtle.Screen()
screen.title("U.S.States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

states = data["state"].to_list()
correct_states = []

count = 0
game_on = True
while game_on:
    input = screen.textinput(
        title=f"{count}/50) Guess the State", prompt=f"What's another state name?"
    ).title()

    if input == "Exit":
        break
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
            print(correct_states)

    else:
        print("Not a state. Please try again")

    if count == 50:
        print("You guessed all the states!")
        game_on = False


unguessed_states = states
print(f"This is all states:\n{unguessed_states}")
print(f"This is all guessed states:\n{correct_states}")
for state in correct_states:
    if state in unguessed_states:
        unguessed_states.remove(state)
print(f"This is all unguessed states:\n{unguessed_states}")
unguessed_dict = {
    "State": unguessed_states,
}

unguessed_df = pandas.DataFrame(unguessed_dict)
unguessed_df.to_csv("unguessed_states.csv")

turtle.exitonclick()