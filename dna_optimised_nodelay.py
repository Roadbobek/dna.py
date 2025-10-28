# An optimised version of dna.py that i wrote in a slightly better physical state.
# Roadbobek, 28/10/25, <3

import time

DELAY = 0.02
WIDTH = 120
# HAVE TO BE SAME LENGTH!
CHARS = '-#-#-#-#-#-#-'
CHARS_2 = '#-#-#-#-#-#-#'

CHARS_LEN = len(CHARS)
position = 0
direction = 'r'
RIGHT_STOP = WIDTH - CHARS_LEN
chars_selection = CHARS
while True:
    left_space = position
    # right_space = (WIDTH - 1) - position - (CHARS_LEN - 1)

    if direction == "r" and position != RIGHT_STOP:
        position += 1
    elif position == RIGHT_STOP:
        direction = "l"
        position -= 1

    elif direction == "l" and position != 0:
        position -= 1
    elif position == 0:
        direction = "r"
        position += 1

    if chars_selection == CHARS:
        chars_selection = CHARS_2
    else:
        chars_selection = CHARS

    print(f"{" " * left_space}{chars_selection}")
    
    # time.sleep(DELAY)
