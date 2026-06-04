n = 4
print("Counting Game", "n =", n)

total = n * (n+1) // 2
print("One step way:","|Steps = 1", "total =",total)

a = 0
steps = 0

for i in range(1, n+1):
    a += i
    steps += 1

print("n step way:","|Steps =",steps , "total =",a)

a = 0
steps = 0

for i in range(1, n+1):
    for x in range(0, i):
        a += 1
        steps += 1

print("nested loop way:","|Steps =",steps , "total =",a)

n = 10

total = n * (n+1) // 2
print("One step way:","|Steps = 1", "total =",total)

a = 0
steps = 0

for i in range(1, n+1):
    a += i
    steps += 1

print("n step way:","|Steps =",steps , "total =",a)

a = 0
steps = 0

for i in range(1, n+1):
    for x in range(0, i):
        a += 1
        steps += 1

print("nested loop way:","|Steps =",steps , "total =",a)