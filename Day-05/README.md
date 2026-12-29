# Day 05 - Clean and Split Text into Sentences

## Objective
Clean raw text by removing unnecessary whitespace, split the text into individual sentences, display each sentence, and count the extracted sentences.

## Done when
**Show outputs for five examples with punctuation and numbers.**

## Files
- `clean_split_sentences.py` - Python script that processes five text examples.
- `requirements.txt` - required Python package.
- `results/colab_output.webp` - screenshot from the earlier single-example run. This is previous evidence and does not yet demonstrate the updated five-example requirement.

## What the five examples cover
1. Multiple spaces, exclamation marks, commas, and numbers.
2. A date, a time, and a number.
3. A decimal amount, a semicolon, and numbers.
4. Repeated exclamation marks and percentages.
5. A year, quantities, commas, and question punctuation.

## Steps performed
1. Import Python's `re` module and NLTK's `sent_tokenize`.
2. Download NLTK's `punkt_tab` tokenizer data.
3. Store five example text passages in a Python list.
4. Use a regular expression to replace repeated whitespace with a single space.
5. Strip leading and trailing whitespace from each example.
6. Split each cleaned example into sentences using NLTK.
7. Print the original text, cleaned text, each sentence, and the sentence count for all five examples.

## Libraries used
- **re:** regular-expression support for text cleaning; included with Python.
- **NLTK:** Natural Language Toolkit, used for sentence tokenization.

## How to run
Install NLTK:

```bash
python -m pip install -r requirements.txt
```

Run the script:

```bash
python clean_split_sentences.py
```

The first run downloads the `punkt_tab` tokenizer resource. An internet connection is required for this download.

## Expected output
The program displays five clearly labelled examples. For every example it shows the original text, cleaned text, numbered sentences, and total sentence count. At the end, it prints:

```text
All 5 examples processed successfully!
```

## Previous execution evidence
The existing screenshot shows the earlier single-example version with four extracted sentences. Run the updated five-example script in Google Colab and upload a fresh screenshot to demonstrate the new completion requirement.

![Earlier single-example Google Colab output](results/colab_output.webp)

## Learning outcome
Practised basic text preprocessing, regular expressions, whitespace normalization, sentence tokenization, punctuation handling, and sentence counting across multiple examples.
