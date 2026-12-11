elements = [1, 2, 4, 6, 8, 10]
target = 10

left = 0
right = len(elements) - 1
is_found = False

while left < right:
    sum = elements[left] + elements[right]
    if sum == target:
        is_found = True
        break
    elif sum > target:
        right -= 1
    else:
        left +=1
print(is_found)

