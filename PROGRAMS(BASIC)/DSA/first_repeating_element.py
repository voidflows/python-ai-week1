elements = [10, 10, 5, 5, 5, 5]
frequency = {}

for element in elements:
    frequency[element] = frequency.get(element,0) + 1


result = None

for key,value in frequency.items():
    if value > 1:
        result = key
        break
print(result)