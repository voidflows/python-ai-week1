elements = [12, 35, 7, 42, 19]
largest = float('-inf')
sec_largest = float('-inf') # inf = infinity

for element in elements:
    if element > largest:
        sec_largest = largest
        largest = element
    elif element > sec_largest and element != largest:
        sec_largest = element
# print(sec_largest)
if sec_largest == float('-inf'):
    print(None)
else:
    print(sec_largest)