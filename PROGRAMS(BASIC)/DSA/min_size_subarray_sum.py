elements = [2, 3, 1, 2, 4, 3]
target = 7

left = 0
window_sum = 0
min_length = float('inf')

for right in range(len(elements)):

    window_sum += elements[right] # Expand the window

    while window_sum >= target:

        length = right - left + 1 # Update the answer

        if length < min_length:
            min_length = length

        window_sum -= elements[left] #Shrink the Window
        left += 1

if min_length == float('inf'):
    print(0)
else:
    print(min_length)