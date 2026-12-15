word1 = "listen"
word2 = "silent"

frequency1 = {}
frequency2 = {}

for ch in word1:
    frequency1[ch] = frequency1.get(ch,0) + 1
for ch in word2:
    frequency2[ch] = frequency2.get(ch,0) + 1


print(frequency1 == frequency2)
    