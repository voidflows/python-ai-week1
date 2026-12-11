elements = [1, 1, 2, 2, 3]
left = 0
right = 1

while right < len(elements):
    if elements[left] != elements[right]:
        left += 1
        elements[left] = elements[right]
    right += 1
if len(elements) == 0:
    k=0
else:
    k = left + 1
print(k)
print(elements[:k])
    