import math, sys

DEBUG = False

def p(*objects):
    if DEBUG: print(*objects)

buttons = []

with open("input.txt") as inputfile:
    raw_buttons = [i[1:-1] for i in inputfile.read().split()]
    p(raw_buttons)
    for button in raw_buttons:
        if button.startswith('*'):
            buttons.append(lambda x, b=button: x*(int(b[1])))
        elif button.startswith('/'):
            buttons.append(lambda x, b=button: math.floor(x/(int(b[1]))))
        elif '->' in button:
            buttons.append(lambda x, b=button:(int(b[3])) if x == 0 else int(str(x).replace(b[0],b[3])))
        elif button == 'oct':
            buttons.append(lambda x, b=button: int(oct(x)[2:]))
        elif button == 'bksp':
            buttons.append(lambda x, b=button: math.floor(x/10))
        else:
            buttons.append(lambda x, b=button: (int(b)) if x == 0 else 10*x + (int(b)))

p(buttons)

possible_numbers = {}

for i in range(len(buttons)):
    # Check 1 button:
    possible_numbers[buttons[i](0)] = 1

    for j in range(len(buttons)):
        # Check 2 buttons:
        possible_numbers[buttons[j](buttons[i](0))] = 1

        for k in range(len(buttons)):
            # Check 3 buttons:
            possible_numbers[buttons[k](buttons[j](buttons[i](0)))] = 1

p(possible_numbers.keys())
print(f"Sum of possible inputs for max 3 buttons: {sum(possible_numbers.keys())}")

possible_numbers = {}

sys.setrecursionlimit(100000) # Was too lasy to find a better solution, so this fixed it

def recursively_button_press(button, last=0):
    try:
        r = button(last)
    except RecursionError:
        return
    if r in possible_numbers: return
    if r == last: return
    if r > 9999: return
    possible_numbers[r] = 1
    for b in buttons:
        recursively_button_press(b, r)

[recursively_button_press(b) for b in buttons]
print(f"Sum of all posibilities with no limit on button presses: {sum(possible_numbers.keys())}")
