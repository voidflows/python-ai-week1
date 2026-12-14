elements = [1, 2, 2, 3, 1, 4, 2]
frequency = {}

for element in elements:
    if element in frequency:
        frequency[element] +=1
    else:
        frequency[element] = 1
print(frequency)
