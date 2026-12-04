bronze_score = 0
silver_score = 0
gold_score = 0

def get_names(file_name):
    leaderboard_file = open(file_name, "r")
    names = []
    for line in leaderboard_file:
        leader_name = line.split(",")[0]
        names.append(leader_name)
    leaderboard_file.close()

    return names

def get_score(file_name):
    leaderboard_file = open(file_name, "r")
    scores = []
    for line in leaderboard_file:
        scores.append(line.split(",")[1])
    leaderboard_file.close()

    return scores


def update_leaderboard(file_name, leader_names, leader_scores, player_name, player_score):
    index = 0
    for (score, name) in zip(leader_scores, leader_names):
        if int(score) <= int(player_score):
            leader_scores.insert(index, player_score)
            leader_names.insert(index, player_name)
            print(leader_names)
            if len(leader_names) > 5:
                leader_names.pop()
                leader_scores.pop()
            break
        index += 1

    # TODO 12: store the latest leaderboard back in the file
    leaderboard_file = open(file_name, "w")
    updated_file = ""
    for x in range(len(leader_names)):
        updated_file = updated_file + f"{leader_names[x].strip()},{str(leader_scores[x]).strip()}\n"
    print(updated_file)
    leaderboard_file.write(updated_file)
    leaderboard_file.close()


# draw leaderboard and display a message to player
def draw_leaderboard(high_scorer, leader_names, leader_scores, turtle_object, player_score):
    # clear the screen and move turtle object to (-200, 100) to start drawing the leaderboard
    font_setup = ("Arial", 20, "normal")
    turtle_object.clear()
    turtle_object.penup()
    turtle_object.goto(-160, 100)
    turtle_object.hideturtle()
    turtle_object.down()

    # loop through the lists and use the same index to display the corresponding name and score, separated by a tab space '\t'
    for index in range(len(leader_names)):
        turtle_object.write(str(index + 1) + "\t" + leader_names[index] + "\t" + str(leader_scores[index]),
                            font=font_setup)
        turtle_object.penup()
        turtle_object.goto(-160, int(turtle_object.ycor()) - 50)
        turtle_object.down()

    # move turtle to a new line
    turtle_object.penup()
    turtle_object.goto(-160, int(turtle_object.ycor()) - 50)
    turtle_object.pendown()

    # TODO 14: display message about player making/not making leaderboard
    '''
      turtle_object.write("Congratulations!\nYou made the leaderboard!", font=font_setup)
      turtle_object.write("Sorry!\nYou didn't make the leaderboard.\nMaybe next time!", font=font_setup)
    '''

    # move turtle to a new line
    turtle_object.penup()
    turtle_object.goto(-160, int(turtle_object.ycor()) - 50)
    turtle_object.pendown()

    # TODO 15: Display a gold/silver/bronze message if player earned a gold/silver/or bronze medal; display nothing if no medal
    '''
      turtle_object.write("You earned a gold medal!", font=font_setup)
      turtle_object.write("You earned a silver medal!", font=font_setup)
      turtle_object.write("You earned a bronze medal!", font=font_setup)
    '''

leader_names = get_names("leaderboard.txt")
leader_scores = get_score("leaderboard.txt")
update_leaderboard("leaderboard.txt", leader_names, leader_scores, "me", 11)