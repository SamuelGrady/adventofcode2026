map = []

width = height = 0

with open("input.txt") as inputfile:
    for line in inputfile.read().strip().split():
        height += 1
        width = len(line.strip())
        trees_in_row = []
        for square,i in zip(line.strip(),range(len(line.strip()))):
            if square == '#': trees_in_row.append(i)
        map.append(tuple(trees_in_row))

num_big_squares = 0

for a in range(0,height-1):
    for b in range(a+1,height):
        print(a,b)
        matches = 0
        square_height = b-a
        for i in map[a]:
            if i in map[b] and (i+square_height) in map[a] and (i+square_height) in map[b]: matches += 1
        print(f"found {matches} matches")
        if matches >= 1: num_big_squares += matches

print(f"There are {num_big_squares} non-rotated squares made by the trees")

# Now the same but with rotated squares
# Plan: pick the "top" two corners, see if they exist, and then see if the coresponding "bottom" corners exist

# print(map)

num_big_squares = 0

#This went through several versions. I don't knwo why it's working now or what exactly it's doing, but it works and I'm done
for y1 in range(height):
    for y2 in range(y1, height):
        for x1 in map[y1]:
            for x2 in map[y2]:
                dx, dy = x2 - x1, y2 - y1
                if dx <= 0:
                    continue
                x3, y3 = x1 - dy, y1 + dx
                x4, y4 = x2 - dy, y2 + dx
                if y3 >= height or y4 >= height:
                    continue
                if x3 in map[y3] and x4 in map[y4]:
                    num_big_squares += 1

print(f"There are {num_big_squares} squares made by the trees")