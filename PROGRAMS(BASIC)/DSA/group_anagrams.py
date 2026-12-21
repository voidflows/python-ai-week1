words = ["eat", "tea", "tan", "ate", "nat", "bat"]
groups = {}

for word in words:
    key = sorted(word)
    key = "".join(key)
    if key not in groups:
        groups[key] = []
    groups[key].append(word)
    
print(groups)