# Task 11: Character Tokenizer
# Encode text into character IDs and decode IDs back into text.

# Step 1: Three example sentences
sentences = [
    "Hello World!",
    "Python is easy.",
    "I love AI 2026!"
]

# Step 2: Build a vocabulary using all characters in the examples.
# set() keeps each character only once.
all_text = "".join(sentences)
vocabulary = sorted(set(all_text))

# Create character-to-number and number-to-character dictionaries.
char_to_id = {}

for index, char in enumerate(vocabulary):
    char_to_id[char] = index

id_to_char = {}

for char, index in char_to_id.items():
    id_to_char[index] = char


# Step 3: Encode text into a list of character IDs.
def encode(text):
    tokens = []

    for char in text:
        if char not in char_to_id:
            raise ValueError(f"Unseen character: {repr(char)}")

        tokens.append(char_to_id[char])

    return tokens


# Step 4: Decode a list of character IDs back into text.
def decode(tokens):
    text = ""

    for token in tokens:
        if token not in id_to_char:
            raise ValueError(f"Unknown token ID: {token}")

        text += id_to_char[token]

    return text


# Step 5: Encode and decode the three examples.
print("CHARACTER TOKENIZER")
print("-------------------")

for sentence in sentences:
    encoded = encode(sentence)
    decoded = decode(encoded)

    print("\nOriginal Text:", sentence)
    print("Encoded:", encoded)
    print("Decoded:", decoded)
    print("Match:", sentence == decoded)


# Step 6: Test a character that is not in the vocabulary.
print("\nUNSEEN CHARACTER TEST")
print("---------------------")

try:
    encoded = encode("Hello World @")
    print("Encoded:", encoded)

except ValueError as error:
    print("Error:", error)
