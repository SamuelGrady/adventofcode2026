instructions = input('Program ?>')
print()

k = {i:j for i,j in zip('roygbv',range(6))}

last = 0
sum_total = 0

for inst in instructions:

    distance_needed = (k[inst] - last) % 6
    if distance_needed == 0: distance_needed = 6

    sum_total += distance_needed
    
    last = int(k[inst])

print("total distance with original program")
print(sum_total)

c = {i:0 for i in k}
for i in instructions: c[i] += 1
print(c)

last = 0
better_prog = ''

for _ in range(len(instructions)):
    best = 0
    for i in range(last+6, last, -1):
        j = 'roygbv'[i%6]
        if c[j] > 0:
            best = j
            break
    else:
        print("Something has gone wrong. Fix your code")
    c[best] -= 1
    # print(f'At {last} found {best} as best')
    better_prog += j
    last = k[j]

# print(better_prog)

last = 0
sum_total = 0

for inst in better_prog:

    distance_needed = (k[inst] - last) % 6
    if distance_needed == 0: distance_needed = 6

    sum_total += distance_needed
    
    last = int(k[inst])

print("total distance with modified program for max distance")
print(sum_total)