elements = [4, 5, 1, 2, 1, 4, 5]
frequency = {}

for element in elements:
    if element in frequency:
        frequency[element] += 1
    else:
        frequency[element] = 1

result = None

for key, value in frequency.items():
    if value == 1:
        result = key
        break

print(result)

# ------------------------Approach 2----------------------------------

# elements = [4, 5, 1, 2, 1, 4, 5]
# frequency = {}

# for element in elements:
#     frequency[element] = frequency.get(element, 0) + 1

# result = None

# for element in elements:
#     if frequency[element] == 1:
#         result = element
#         break

# print(result)