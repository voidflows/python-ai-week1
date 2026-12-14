elements = [3, 2, 3, 4, 5, 3, 1]
target = 3

left = 0
right = 0

while right < len(elements):
    if elements[right] == target:
        right += 1
    else:
        elements[left],elements[right]= elements[right],elements[left]
        left +=1
        right +=1
print(elements)
    
    
