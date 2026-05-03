import cryptography, score, visual

users = []
passes = []

def acceptable(value):
    global bad_chars, bad_char_pos, correction_string
    bad_chars = []
    bad_char_pos = []
    impossible = False
    pos = 0
    correction_string = ""
    for char in value:
        possible = (33 <= ord(char) <= 126) and (char != ",") and (char != '"')
        if not possible:
            impossible = True
            bad_chars.append(char)
            bad_char_pos.append(pos)
            correction_string += "^"
        else:
            correction_string += " "
        pos += 1
    if impossible == True:
        return False
    else:
        return True

def strong_pass(value):
    global conditions
    value = str(value)
    conditions = []
    
    too_short = (len(value) < 8)
    no_nums = (value.isalpha())
    no_letters = (value.isdecimal())
    no_caps = (value.islower())
    no_lower = (value.isupper())
    not_special = (value.isalnum())
    
    if (too_short or
        no_nums or
        no_letters or
        no_caps or
        no_lower or
        not_special):
        conditions.append("Password was too weak it should:")
        if too_short:
            conditions.append("- Be at least 8 characters long")
        if no_nums:
            conditions.append("- Contain at least 1 number")
        if no_letters:
            conditions.append("- Contain at least 1 letter")
        if no_caps:
            conditions.append("- Contain at least 1 capital letter")
        if no_lower:
            conditions.append("- Contain at least 1 lower case letter")
        if not_special:
            conditions.append("- Contain at least 1 special character")
    return conditions

def update_users():
    global users
    users = []
    with open("users.txt", "r") as f:
      for user_data in f:
        if user_data[len(user_data)-1] == "\n":
            users.append(cryptography.decrypt(user_data[:-1]))
        else:
            users.append(cryptography.decrypt(user_data))

def update_passes():
    global passes
    passes = []
    with open("passes.txt", "r") as f:
      for user_data in f:
        if user_data[len(user_data)-1] == "\n":
            passes.append(cryptography.decrypt(user_data[:-1]))
        else:
            passes.append(cryptography.decrypt(user_data))

def update_access():
    global users, passes
    update_users()
    update_passes()

def check():
    global users, passes

    ai = input("Do you want to play the AI (DiceBot): ")
    if ai.lower() != "yes":
        username = input("Username: ")
        password = input("Password: ")
        update_access()

        while ((username not in users) or 
            (password != passes[users.index(username)])):
            if username in users:
                if password == passes[users.index(username)]:
                    break
                else:
                    visual.bad_print("Wrong password")
            else:
                visual.bad_print("User doesn't exist")

            print()
            username = input("Username: ")
            password = input("Password: ")
            
            update_access()
        update_access()
        score.get_high_score(username)
    else:
        username = "dicebot"

    update_access()
    return username

def register():
    global users, passes, conditions
    update_access()
    num_to_reg = int(input("How many accounts do you want to register: "))
    for i in range(num_to_reg):
        print("Register")
        username = input("Username: ")
        password = input("Password: ")
        strong_pass(password)

        #variables for better if statemnt
        user_in_users = (username in users)
        user_too_long = (len(username) > 20)
        bad_username = (acceptable(username) == False)
        bad_password = (acceptable(password) == False)
        weak_password = (conditions != [])
        
        print()
        while (
            user_in_users or 
            user_too_long or 
            bad_username or 
            bad_password or
            weak_password):
            if weak_password:
                visual.bad_print("This is important for your security!")
                for condition in conditions:
                    visual.bad_print(condition)
                password = input("Password: ")
            elif bad_username:
                print(username)
                print(correction_string)
                visual.bad_print("Username has invalid characters here, it must only have these characters.")
                for i in range(33, 127):
                    if chr(i) == "," or chr(i) == '"':
                        continue
                    else:
                        print(chr(i) + ", ", end = "")
                print()
                username = input("Username: ")
            elif bad_password:
                print(password)
                print(correction_string)
                visual.bad_print("Password has invalid characters here, it must only have these characters.")
                for i in range(33, 127):
                    if chr(i) == "," or chr(i) == '"':
                        continue
                    else:
                        print(chr(i) + ", ", end = "")
                print()
                password = input("Password: ")
            elif user_too_long:
                visual.bad_print("Username over 20 characters")
                username = input("Username: ")
            elif user_in_users:
                visual.bad_print("Username taken")
                username = input("Username: ")
            user_in_users = (username in users)
            user_too_long = (len(username) > 12)
            bad_username = (acceptable(username) == False)
            bad_password = (acceptable(password) == False)
            strong_pass(password)
            weak_password = (conditions != [])
            print()

        with open("users.txt", "a") as f:
            f.write(cryptography.encrypt(username) + "\n")
        with open("passes.txt", "a") as f:
            f.write(cryptography.encrypt(password) + "\n")

        update_access()
        print()

def login():
    update_access()
    print("Log in player 1")
    player1 = check()
    print()
    
    print("Log in player 2")
    player2 = check()
    print()
    
    return player1, player2
