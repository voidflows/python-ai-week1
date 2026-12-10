elements = [12, 35, 7, 42, 19]
smallest = float('inf')
sec_smallest = float('inf')

for element in elements:
    if element < smallest:
        sec_smallest = smallest
        smallest = element
    elif element < sec_smallest and element != smallest:
        sec_smallest = element
if sec_smallest == float('inf'):
    print(None)
else:
    print(sec_smallest)