ids = {}
with open("input.txt") as inputfile:
    for line in inputfile.read().strip().split('\n'):
        if line in ids:
            ids[line] += 1
        else:
            ids[line] = 1

# print(ids)

x = [f"{ids[i]},{i}" for i in ids]
x.sort()
# print(x)

multtotal = 1

for i in range(-1,-4,-1):
    multtotal *= int(x[i].split(',')[1])

print("3 most common")
print(multtotal)

multtotal = 1

for i in range(0,3):
    multtotal *= int(x[i].split(',')[1])

print("3 lesat common")
print(multtotal)