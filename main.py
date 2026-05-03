import random, access
key = ""
key_value = 0
shift = 0

def update_key_value():
    global key, key_value, shift
    key_value = 0
    for char in key:
        key_value += ord(char)
    shift = key_value % 128

def keygen():
    newkey = ""
    for i in range(10): newkey += chr(random.randint(33,126))
    return newkey

def setup():
    global key
    
    with open("run_data.txt", "r+") as f:
        lines = f.readlines()
        x = 0
        if not len(lines):
            key = keygen()
            f.seek(0)
            f.write(str(1) + "\n" + key)
            msg = "Key set up successfully"
        if len(lines) >= 2:
            key = lines[1].strip()
            msg = "Key already set up"
    update_key_value()

    with open("users.txt", "r+") as f:
        present_u = False
        for line in f:
            if encrypt("dicebot") in line:
                present_u = True
              
    with open("passes.txt", "r+") as f:
        present_p = False
        for line in f:
            if encrypt("dicebot") in line:
                present_p = True

    if present_u ^ present_p:
        print("File corrupted!!! Reset to default")
    elif present_u or present_p:
        print("Dicebot setup already")
    else:
        with open("users.txt", "a") as f:
            f.write(encrypt("dicebot") + "\n")
        with open("passes.txt", "a") as f:
            f.write(encrypt("dicebot") + "\n")
        print("DiceBot set up successfully")
    return msg

def encrypt(value):
    global key_value, shift

    new_value = ""
    for char in value:
        new_char = ""
        new_char = ord(char) + shift
        while (33 <= new_char <= 126) == False:
            new_char -= 93
        new_value += chr(new_char)
    return new_value

def decrypt(value):
    global key_value, shift

    new_value = ""
    for char in value:
        new_char = ""
        new_char = ord(char) - shift
        while (33 <= new_char <= 126) == False:
            new_char += 93
        new_value += chr(new_char)
    return new_value

def returnkey():
    global key
    return key
