from collections import Counter

def word_frequency():
    # Step 1: Get paragraph input
    paragraph = input("Enter a paragraph: ")

    # Step 2: Save to a text file
    with open("paragraph.txt", "w") as file:
        file.write(paragraph)

    # Step 3: Read the file content
    with open("paragraph.txt", "r") as file:
        text = file.read()

    # Step 4: Normalize text (ignore case + remove punctuation)
    words = text.lower().replace(",", "").replace(".", "").split()

    # Step 5: Count frequency using dictionary
    word_count = Counter(words)

    # Step 6: Display top 5 frequent words
    print("\nTop 5 most frequent words:")
    for word, count in word_count.most_common(5):
        print(f"{word}: {count}")


# Run program
word_frequency()
