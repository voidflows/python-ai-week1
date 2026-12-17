elements1 = [1, 2, 2, 3, 4]
elements2 = [2, 2, 4, 6]

frequency1 = {}
frequency2 = {}

for element in elements1:
    frequency1[element] = frequency1.get(element,0) + 1
for element in elements2:
    frequency2[element] = frequency2.get(element,0) + 1

result = []

for key in frequency1.keys():
    if key in frequency2:
        count = min(frequency1[key],frequency2[key])
        result.extend([key] * count)
print(result)
