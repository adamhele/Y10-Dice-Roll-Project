import sys, shutil, time

_print = sys.stdout.shell.write

formats = ["KEYWORD",
           "STRING",
           "BUILTIN",
           "COMMENT",
           "DEFINITION",
           "ERROR"]

def t_update():
    global t_size
    t_size = shutil.get_terminal_size()[:][0]

def banner(message):
    global t_size
    t_update()
    banner = "".center(t_size, "░") + "\n"
    banner += message.center(t_size, "░") + "\n"
    banner += "".center(t_size, "░") + "\n"
    pause()
    _print(banner, "KEYWORD")
    pause()
    print()

def pause():
    global t_size
    t_update()
    _print("".center(t_size, "░"), "COMMENT")
    print()

def bad_print(value):
    _print(value, "ERROR")
    print()
