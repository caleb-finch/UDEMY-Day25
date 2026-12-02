#####Manipulate the CSV to extract data from it

# import csv

# with open("weather_data.csv") as data_files:
#     data = csv.reader(data_files)
#     temperatures = []
#     for row in data:
#         if row[1] != 'temp':
#             temperatures.append(int(row[1]))           
# print(temperatures)

import pandas

data = pandas.read_csv("weather_data.csv")
# print(type(data))
# print(type(data["temp"]))

# data_dict = data.to_dict()
# print(data_dict)

# print(data["temp"].to_list())
# temp_list = data["temp"].to_list()
# # total_temp = sum(temp_list)

# # print(total_temp)
# # print(len(temp_list))
# # avg_temp = total_temp / len(temp_list)
# # print(avg_temp)

# print(data["temp"].max())

#Get Data in Columns
# print(data["condition"])
# print(data.condition)

#Get Data in Row
print(data[data.day == "Monday"])
print(data[data.temp == data.temp.max()])

monday = data[data.day == "Monday"]
print(monday)
print(monday.temp[0])
monday_temp_celsius = monday.temp[0]

monday_temp_fahr = (monday_temp_celsius * (9/5)) + 32
print(monday_temp_fahr)

#Create a dataframe from scratch

# data_dict = {
#     "students": ["Amy", "James", "Angela"],
#     "scores": [76, 56, 65]
# }
# data = pandas.DataFrame(data_dict)
# data.to_csv("new_data.csv")

##SQUIRREL LESSON
            #MY VERSION##
# data = pandas.read_csv("Squirrel_Data.csv")
# furcolors = data["Primary Fur Color"].to_list()
# grey = 0
# red = 0
# black = 0
# for color in furcolors:
#     if color == "Gray":
#         grey += 1
#     elif color == "Cinnamon":
#         red += 1
#     elif color == "Black":
#         black += 1
# print(grey)
# print(red)
# print(black)

# squirrel_dict = {
#     "Fur Colors": ["Grey", "Red", "Black"],
#     "Count": [grey, red, black],
# }

# squirrel_dataframe = pandas.DataFrame(squirrel_dict)
# squirrel_dataframe.to_csv("fur_color.csv")

            ##ANGELA'S Version##

# data = pandas.read_csv("Squirrel_Data.csv")
# grey_squirrels_count = len(data[data["Primary Fur Color"] == "Gray"])
# red_squirrels_count = len(data[data["Primary Fur Color"] == "Cinnamon"])
# black_squirrels_count = len(data[data["Primary Fur Color"] == "Black"])


# squirrel_dict = {
#     "Fur Colors": ["Grey", "Red", "Black"],
#     "Count": [grey, red, black],
# }

# squirrel_df = pandas.DataFrame(squirrel_dict)
# squirrel_df.to_csv("fur_color.csv")

# print(grey_squirrels_count)
# print(red_squirrels_count)
# print(black_squirrels_count)

