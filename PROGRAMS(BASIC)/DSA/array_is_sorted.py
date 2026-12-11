elements = [10, 20, 30, 40, 50]
is_sorted = True

for i in range(0,len(elements) - 1):
    if elements[i] > elements[i + 1]:
        is_sorted = False
        break
print(is_sorted)