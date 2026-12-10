elements = [1, 2, 3, 4]
left = 0 #index positions
right = len(elements) - 1 # 4-1 =3

while left < right:
    elements[left],elements[right] = elements[right],elements[left]
    left +=1
    right -= 1
print(elements)