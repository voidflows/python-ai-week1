elements = [15, 8, 23, 4, 19]
smallest = elements[0]

for element in elements:
    if smallest > element:
        smallest = element
print(smallest)