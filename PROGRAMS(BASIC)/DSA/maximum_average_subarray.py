elements = [1, 12, -5, -6, 50, 3]
k = 4

window_sum = 0

for i in range(k):
    window_sum += elements[i]

maximum_average = window_sum / k

for i in range(k,len(elements)):
    window_sum += elements[i] - elements[i - k]
    average = window_sum / k

    if average > maximum_average:
        maximum_average = average
print(maximum_average)
