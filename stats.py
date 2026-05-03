import os, stats

dirname = os.path.dirname(__file__)

num_lines = 0
scores = []

def get_high_score(player):
    global scores
    update_scores_list()
    users_scores = []
    rolls = []
    position = 1
    badges = []
    pos_counter = 1
    keep_counting = True
    if len(scores) != 0:
        for entry in scores:
            #Gets reference score and player
            refplayer = entry.split(",")[1]#[:-1]
            if player == refplayer:
                keep_counting = False
                users_scores.append(int(entry.split(",")[0]))
            if keep_counting:
                pos_counter += 1
        with open("rolls.txt", "r") as f:
            for entry in f:
                refplayer = entry.split(",")[1][:-1]
                if refplayer == player:
                    rolls.append(int(entry.split(",")[0]))
        if len(rolls) != 0 and len(users_scores) != 0:
            avg = sum(users_scores)/len(users_scores)
            avg_roll = sum(rolls)/len(rolls)
            print("Welcome, " + player)
            print("Your high-score is      : " + str(max(users_scores))[:5])
            print("That puts you           : " + str(pos_counter)[:5])
            print("Your low-score is       : " + str(min(users_scores))[:5])
            print("Your average roll is    : " + str(avg_roll)[:5])
            print("Your average is         : " + str(avg)[:5])
            if input("Do you want to send your statistics: ").lower() == "yes":
                stats.send(player)
        else:
            print("Welcome, " + player + " this is the first time you've played!")
    else:
        print("There is no data to show since you haven't ran the program before.")

def update_num_lines(file_name):
    global num_lines
    with open(file_name, "r") as f:
        num_lines = sum(1 for line in f)

def update_scores_list():
    global scores
    scores = []
    update_num_lines("scores.txt")
    with open("scores.txt", "r") as f:
        for line in f:
            entry = line
            if entry[-1] == "\n":
                scores.append(entry[:-1])
            else:
                scores.append(entry)

def intergrate(score, player):
    global num_lines, scores
    
    update_scores_list()
    message_to_insert = str(score) + "," + player + "\n"
    
    if num_lines == 0:
        scores = [message_to_insert[:-1]]
        print("That is 1st place!")
    else:
        x = 0
        for entry in scores:
            #Gets reference score and player
            refscore = int(entry.split(",")[0])
            refplayer = entry.split(",")[1][:-1]
            if score >= refscore:
                scores.insert(x, message_to_insert[:-1])
                break
            x += 1
        scores.append(message_to_insert[:-1])
            
    with open("scores.txt", "w") as f:
        f.write('\n'.join(scores))

'''
    with open("scores.txt", "r+") as f:
        if num_lines == 0:
            f.write(str(score) + "," + player + "\n")
        else:
            x = 0
            for entry in f:            
                #Gets reference score and player
                refscore = int(entry.split(",")[0])
                if entry[len(entry)-1] == "\n":
                    refplayer = entry.split(",")[1][0:-1]
                else:
                    refplayer = entry.split(",")[1]
                    
                f.seek(x)

                if score >= refscore:
                    f.write(str(score) + "," + player + "\n")
                    break
                
                if player == player:
                    return "not a new high score"
                    break
                
                x += 1
'''

'''
def update_scores():
    global scores, players
    with open("scores.txt", "r") as f:
        for entry in f:
            score = str(entry.split(",")[0])
            if entry[len(entry)-1] == "\n":
                player = entry.split(",")[1][0:-1]
            else:
                player = entry.split(",")[1]
            
            pos_to_insert = len(scores)-1

            while int(score) > int(scores[pos_to_insert]) and pos_to_insert > 0:
                pos_to_insert -= 1

            print(score)
            print(player)
            
            scores.insert(pos_to_insert, score)
            players.insert(pos_to_insert, player)
'''

def leaderboard(num_to_show):
    update_scores_list()
    global num_lines

    if num_lines < num_to_show:
        num_to_show = num_lines

    print(" " + "\t" + "|"
          + "Score" + "\t" + "|"
          + "Player" + "\t")

    with open("scores.txt", "r") as f:
        x = 0
        for entry in f:
            if x == num_to_show:
                break
            
            num_to_print = x + 1
            score_to_print = str(entry.split(",")[0])
            if entry[len(entry)-1] == "\n":
                player_to_print = entry.split(",")[1][:-1]
            else:
                player_to_print = entry.split(",")[1]

            print(str(num_to_print) + "\t" + "|"
                  + score_to_print + "\t" + "|"
                  + player_to_print + "\t")
            x += 1
