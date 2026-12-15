elements = [1, 3, 2, 3, 4, 3, 2, 2, 3]
frequency = {}

for element in elements:
    frequency[element] = frequency.get(element,0) + 1

max = 0
result = None
for key,value in frequency.items():
    if value > max:
        max = value
        result = key
print(result)
