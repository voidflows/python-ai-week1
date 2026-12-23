word = "abciiidef"
k = 3

vowels = "aeiou"
count = 0

for ch in range(k):
    if word[ch] in vowels:
        count += 1
max_count = count

for ch in range(k,len(word)):
    if word[ch - k] in vowels: #outgoing character
        count -= 1
    if word[ch] in vowels: #incoming character
        count += 1

    if count > max_count:
        max_count = count
print(max_count)


# Every time you move the window one position forward:
# - One character leaves the window.
# - One character enters the window.
# - The remaining two characters stay inside.


