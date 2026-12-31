# GenAI & LLM Internship

A collection of daily tasks, practice exercises, and mini-projects completed during my Generative AI and Large Language Model (LLM) internship.

## Goals
- Strengthen Python and machine learning fundamentals.
- Practice deep learning and neural networks.
- Explore Generative AI, LLMs, prompt engineering, and related tools.
- Document each task with code, notes, and results.

## Repository structure

```text
GenAI-LLM-Internship/
├── Day-01/
├── Day-02/
├── Day-03/
├── Day-04/
├── Day-05/
├── Day-06/
├── Day-07/
└── README.md
```

Each daily folder contains the task implementation and, where useful, a short README describing the objective, approach, libraries, and how to run the code. Output screenshots are included as proof when available.

## Daily task log

| Day | Topic | Status |
| --- | --- | --- |
| Day 01 | Set up Python, Git and a virtual environment | Documentation added; local verification pending |
| Day 02 | Clean a student CSV with Pandas and NumPy | Code and anonymized dataset uploaded; local run pending |
| Day 03 | Train a baseline classifier (DummyClassifier vs Decision Tree) | Completed in Google Colab; baseline 50%, Decision Tree 80% |
| Day 04 | Build a neural network using PyTorch | Executed in Colab; training log and loss graph uploaded |
| Day 05 | Clean and split text into sentences | Five Colab examples with punctuation and numbers uploaded as evidence |
| Day 06 | Build a character tokenizer | Character vocabulary, encode/decode functions, and unseen-character handling implemented; code and output proof uploaded |
| Day 07 | Rank short texts by cosine similarity | Used TF-IDF and cosine similarity to rank the top three matches for each of five queries; code and output proof uploaded |

## Day 06: Character Tokenizer

- Created a vocabulary from sample sentences.
- Converted characters into numerical IDs using an encode function.
- Converted token IDs back into text using a decode function.
- Tested how the tokenizer handles an unseen character.
- Files: `Day-06/character_tokenizer.py`, `Day-06/README.md`, and `Day-06/character_tokenizer_proof.png`.

## Day 07: Rank Short Texts by Cosine Similarity

- Prepared a collection of short text documents and five search queries.
- Converted text into TF-IDF vectors using scikit-learn.
- Calculated cosine similarity between each query and the documents.
- Displayed the top three matching texts and their similarity scores for every query.
- Files: `Day-07/cosine_similarity.py`, `Day-07/README.md`, and `Day-07/cosine_similarity_proof.webp`.

## Tech stack

Python • Pandas • NumPy • scikit-learn • Machine Learning • Deep Learning • PyTorch • Generative AI • LLMs

## Note

This repository is intended for learning and portfolio documentation. Do not commit API keys, passwords, private datasets, or confidential company material.
