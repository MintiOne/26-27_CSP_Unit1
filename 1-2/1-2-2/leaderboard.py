class Leaderboard:
    def __init__(self):

        self.bronze_score = 0
        self.silver_score = 0
        self.gold_score = 0

        self.leader_names = []
        self.leader_scores = []

        self.player_name = None
        self.player_score = None

        self.filename = "leaderboard.txt"

    def get_names(self):
        leaderboard_file = open(self.filename, "r")
        self.leader_names = []
        for line in leaderboard_file:
            leader_name = line.split(",")[0]
            self.leader_names.append(leader_name)
        leaderboard_file.close()

    def get_score(self):
        leaderboard_file = open(self.filename, "r")
        self.leader_scores = []
        for line in leaderboard_file:
            self.leader_scores.append(line.split(",")[1])
        leaderboard_file.close()


    def update_leaderboard(self, player_name, player_score):
        index = 0
        for (score, name) in zip(self.leader_scores, self.leader_names):
            if int(score) <= int(player_score):
                self.leader_scores.insert(index, player_score)
                self.leader_names.insert(index, player_name)
                print(self.leader_names)
                if len(self.leader_names) > 5:
                    self.leader_names.pop()
                    self.leader_scores.pop()
                break
            index += 1

        # TODO 12: store the latest leaderboard back in the file
        leaderboard_file = open(self.filename, "w")
        updated_file = ""
        for x in range(len(self.leader_names)):
            updated_file = updated_file + f"{self.leader_names[x].strip()},{str(self.leader_scores[x]).strip()}\n"
        print(updated_file)
        leaderboard_file.write(updated_file)
        leaderboard_file.close()


    # draw leaderboard and display a message to player
    def draw_leaderboard(self, turtle_object, player_score):
        # clear the screen and move turtle object to (-200, 100) to start drawing the leaderboard
        font_setup = ("Arial", 20, "normal")
        turtle_object.clear()
        turtle_object.penup()
        turtle_object.goto(-160, 100)
        turtle_object.hideturtle()
        turtle_object.down()

        # loop through the lists and use the same index to display the corresponding name and score, separated by a tab space '\t'
        for index in range(len(self.leader_names)):
            turtle_object.write(str(index + 1) + "\t" + self.leader_names[index] + "\t" + str(self.leader_scores[index]),
                                font=font_setup)
            turtle_object.penup()
            turtle_object.goto(-160, int(turtle_object.ycor()) - 50)
            turtle_object.down()

        # move turtle to a new line
        turtle_object.penup()
        turtle_object.goto(-160, int(turtle_object.ycor()) - 50)
        turtle_object.pendown()

        # TODO 14: display message about player making/not making leaderboard
        if player_score in self.leader_scores:
            turtle_object.write("Congratulations!\nYou made the leaderboard!", font=font_setup)
        else:
            turtle_object.write("Sorry!\nYou didn't make the leaderboard.\nMaybe next time!", font=font_setup)

        # move turtle to a new line
        turtle_object.penup()
        turtle_object.goto(-160, int(turtle_object.ycor()) - 50)
        turtle_object.pendown()

        if self.leader_scores[0] == player_score:
            turtle_object.write("You earned a gold medal!", font=font_setup)
        if self.leader_scores[1] == player_score:
            turtle_object.write("You earned a silver medal!", font=font_setup)
        if self.leader_scores[2] == player_score:
            turtle_object.write("You earned a bronze medal!", font=font_setup)