elements = [0, 1, 0, 3, 12]

left = 0
right = 0

while right < len(elements):
    if elements[right] != 0:
        elements[left],elements[right] = elements[right],elements[left]
        left += 1
    right += 1
print(elements)