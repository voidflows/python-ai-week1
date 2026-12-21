elements = [2, 1, 5, 1, 3, 2]
k = 3 # Define the window size

window_sum = 0

for i in range(k):
    window_sum += elements[i]

max_sum = window_sum

for i in range(k, len(elements)): # Process the remaining windows
    window_sum += elements[i] - elements[i - k] # Incoming element - Outgoing element

    if window_sum > max_sum:
        max_sum = window_sum

print(max_sum)