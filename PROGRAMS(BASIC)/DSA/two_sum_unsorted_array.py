elements = [2, 7, 11, 15]
target = 9

seen = {}
result = None

for index, element in enumerate(elements):
    complement = target - element

    if complement in seen:
        result = [seen[complement], index]
        break

    seen[element] = index

print(result)