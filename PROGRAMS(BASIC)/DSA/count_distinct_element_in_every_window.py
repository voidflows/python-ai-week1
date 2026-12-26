elements = [1, 2, 1, 3, 4, 2, 3]
k = 4

frequency = {}
result = []

for i in range(k):
    frequency[elements[i]] = frequency.get(elements[i] , 0) + 1
result.append(len(frequency))

for i in range(k,len(elements)):
    outgoing = elements[i - k] # i - k = outgoing index , elements[i - k] gives out going element
    incoming = elements[i]

    frequency[outgoing] -= 1
    if frequency[outgoing] == 0:
        del frequency[outgoing]
    frequency[incoming] = frequency.get(incoming , 0) + 1
    result.append(len(frequency))
print(result)

