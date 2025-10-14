text = "Python Programming"
vowels = "aeiou"
vowel_count = {v: 0 for v in vowels}

for ch in text.lower():
    if ch in vowels:
        vowel_count[ch] += 1

print(vowel_count)