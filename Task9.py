def process_sentence(sentence):
    # Inner function (nested)
    def count_vowels():
        vowels = "aeiouAEIOU"
        return sum(1 for ch in sentence if ch in vowels)

    # Call inner function inside outer function
    vowel_count = count_vowels()

    return sentence, vowel_count


# ---- Main Program ----
user_input = input("Enter a sentence: ")
original, count = process_sentence(user_input)

print("\nOriginal Sentence:", original)
print("Number of vowels:", count)
