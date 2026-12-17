elements = [1, 2, 3, 1]
frequency = {}
is_duplicate = False

for element in elements:
    frequency[element] = frequency.get(element, 0) + 1

    if frequency[element] > 1:
        is_duplicate = True
        break

print(is_duplicate)