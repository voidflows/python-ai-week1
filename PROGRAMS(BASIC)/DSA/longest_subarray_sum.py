elements = [1, 2, 1, 0, 1, 1, 0]
k = 4

left = 0
window_sum = 0
max_length = 0

for right in range(len(elements)):
    window_sum += elements[right]

    while window_sum > k:
        window_sum -= elements[left]
        left += 1

    length = right - left + 1
    if length > max_length:
        max_length = length
print(max_length)
