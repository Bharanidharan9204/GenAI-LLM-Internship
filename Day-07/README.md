# Day 7: Rank Short Texts by Cosine Similarity

## Objective
Rank a collection of short texts according to how similar they are to a search query using cosine similarity.

## Tools and Libraries
- Python
- pandas
- scikit-learn
- TF-IDF Vectorizer
- Cosine Similarity

## How It Works
1. Create a collection of short text documents.
2. Prepare five search queries.
3. Convert the documents into numerical vectors using TF-IDF.
4. Convert each query into a TF-IDF vector.
5. Calculate cosine similarity between the query and every document.
6. Sort the similarity scores and display the top three matches for each query.

## Installation
Install the required libraries:

```bash
python -m pip install pandas scikit-learn
```

## Run the Program
```bash
python cosine_similarity.py
```

## Completion Criteria
- [x] Use five different search queries.
- [x] Display the top three matching texts for each query.
- [x] Show the cosine similarity score for each match.
- [x] Save the program output as proof.

## Files
- `cosine_similarity.py` — Python code for TF-IDF and cosine similarity ranking.
- `cosine_similarity_proof.webp` — Screenshot of the program output.

## Result
The program successfully ranks short texts for all five queries and displays the top three matches with their similarity scores.
