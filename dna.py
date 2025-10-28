# I wrote this on my phone in Nano on Termux while waiting in between appointments at the hospital, off of 2 hours of sleep.
# I fucked up a lot of the math im not good at maths really my head hurts so fucking much, like why am i calculating right spacing?
# Roadbobek 23/10/25 <3

import time

DELAY = 0.02
WIDTH = 50
# HAVE TO BE SAME LENGTH!
CHARS = '-#-#-#-#-#-#-'
CHARS_2 = '#-#-#-#-#-#-#'

CHARS_LEN = len(CHARS)
position = 0
direction = 'r'
WIDTH -= 1
RIGHT_STOP = WIDTH - (CHARS_LEN - 1)
chars_selection = CHARS
while True:
    if position == 0:
        left_space = 0
        right_space = WIDTH - (CHARS_LEN - 1)
    elif position == RIGHT_STOP:
        right_space == 0
        left_space = WIDTH - (CHARS_LEN - 1)
    else:
        left_space = position
        right_space = WIDTH - position - (CHARS_LEN - 1)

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
    #print(f"    <{position} (after calc), {left_space}, {right_space}, {CHARS_LEN}>") # Debug
    time.sleep(DELAY)
