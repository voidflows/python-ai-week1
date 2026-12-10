elements = [10, 25, 30, 45, 50]
target = 30
found = False

for i,element in enumerate(elements):
    if(element == target):
        found = True
        break
if found == True:
    print(i)
else:
    print(-1)