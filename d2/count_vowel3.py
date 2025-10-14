vowels = "aeiou"
text = input("Enter text: ").lower()

vowel_count = {v: text.count(v) for v in vowels}
sorted_vowels = dict(sorted(vowel_count.items(), key=lambda x: x[1], reverse=True))

print("Vowel counts (sorted):")
for v, c in sorted_vowels.items():
    print(f"{v}: {c}")