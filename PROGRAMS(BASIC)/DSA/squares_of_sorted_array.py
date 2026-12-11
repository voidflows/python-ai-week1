elements = [-4, -1, 0, 3, 10]

result = [0] * len(elements)

left = 0
right = len(elements) - 1
position = len(elements) - 1 # Points to where the next largest square should be stored

while left <= right:

    left_square = elements[left] * elements[left]

    right_square = elements[right] * elements[right]

    if left_square > right_square:
        result[position] = left_square
        left += 1
    else:
        result[position] = right_square
        right -= 1

    position -= 1

print(result)