# Day 05 - Clean and Split Text into Sentences

## Objective
Clean raw text by removing unnecessary whitespace, split the text into individual sentences, display each sentence, and count the extracted sentences.

## Files
- `clean_split_sentences.py` - Python script for text cleaning and sentence tokenization.
- `requirements.txt` - required Python package.
- `results/colab_output.webp` - screenshot of the successful Google Colab execution.

## Steps performed
1. Import Python's `re` module and NLTK's `sent_tokenize`.
2. Download NLTK's `punkt_tab` tokenizer data.
3. Define a sample paragraph containing extra spaces and line breaks.
4. Use a regular expression to replace repeated whitespace with a single space.
5. Strip leading and trailing whitespace.
6. Split the cleaned paragraph into sentences using NLTK.
7. Print each sentence with a number and display the total sentence count.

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

## Colab execution result
The uploaded Google Colab screenshot shows:
- Whitespace cleaned in the input paragraph.
- Four sentences successfully extracted.
- Total sentence count: **4**.

![Day 05 Google Colab execution output](results/colab_output.webp)

## Learning outcome
Practised basic text preprocessing, regular expressions, whitespace normalization, sentence tokenization, and counting sentences.
