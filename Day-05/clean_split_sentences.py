import re
import nltk
from nltk.tokenize import sent_tokenize


# Step 1: Download sentence tokenizer data
nltk.download("punkt_tab")


# Step 2: Create five text examples
examples = [
    "Hello   everyone! I have 2 notebooks, 3 pens, and 1 laptop. Let's start NLP.",
    "Our meeting is on 29 December 2026. It starts at 9:30. Please arrive 10 minutes early!",
    "The total cost is 250.50 rupees. I paid 300 rupees; how much is the change?",
    "Wow!!! You scored 95% in the test. Can you improve to 100%?",
    "In 2025, we completed 12 lessons, 5 quizzes, and 3 projects. What's next for 2026?"
]


# Step 3: Clean and split all five examples
for number, text in enumerate(examples, start=1):

    print(f"\n========== EXAMPLE {number} ==========")

    print("\nOriginal Text:")
    print(text)

    # Remove extra spaces and line breaks
    cleaned_text = re.sub(r"\s+", " ", text)
    cleaned_text = cleaned_text.strip()

    print("\nCleaned Text:")
    print(cleaned_text)

    # Split the cleaned text into sentences
    sentences = sent_tokenize(cleaned_text)

    print("\nSplit Sentences:")

    for i, sentence in enumerate(sentences, start=1):
        print(f"{i}. {sentence}")

    print("Total Sentences:", len(sentences))


print("\nAll 5 examples processed successfully!")
