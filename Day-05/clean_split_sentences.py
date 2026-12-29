import re
import nltk
from nltk.tokenize import sent_tokenize


# Step 1: Download sentence tokenizer data
nltk.download("punkt_tab")


# Step 2: Input raw text
text = """
Hello   everyone!   I am learning NLP.

Today I am working on text preprocessing.
It is interesting.
"""


# Step 3: Clean the text
cleaned_text = re.sub(r"\\s+", " ", text)
cleaned_text = cleaned_text.strip()


# Step 4: Display cleaned text
print("Original Text:")
print(text)

print("\\nCleaned Text:")
print(cleaned_text)


# Step 5: Split text into sentences
sentences = sent_tokenize(cleaned_text)


# Step 6: Display individual sentences
print("\\nSplit Sentences:")

for i, sentence in enumerate(sentences, start=1):
    print(f"{i}. {sentence}")


# Step 7: Count total sentences
print("\\nTotal Sentences:", len(sentences))
