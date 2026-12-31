# Day 7 - Rank Short Texts by Cosine Similarity

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Step 1: Create a collection of short texts
documents = [
    "Machine learning is a part of artificial intelligence",
    "Deep learning uses neural networks",
    "Python is a popular programming language",
    "I love learning machine learning",
    "Artificial intelligence helps computers make decisions",
    "Data science uses statistics and programming",
    "Neural networks are used in deep learning",
    "Python is useful for data science",
    "Natural language processing works with text",
    "Machine learning helps computers learn from data",
    "I enjoy playing cricket",
    "Cricket is a popular sport",
    "Football is played around the world",
    "Data analysis helps understand information",
    "Python is used in artificial intelligence"
]

# Step 2: Create five search queries
queries = [
    "machine learning",
    "Python programming",
    "deep learning neural networks",
    "artificial intelligence",
    "data science"
]

# Step 3: Convert documents into numerical vectors
vectorizer = TfidfVectorizer()
document_vectors = vectorizer.fit_transform(documents)

# Step 4: Search each query
for query in queries:

    # Convert query into a numerical vector
    query_vector = vectorizer.transform([query])

    # Step 5: Calculate cosine similarity
    scores = cosine_similarity(query_vector, document_vectors)[0]

    # Step 6: Get the top three matching documents
    top_indices = scores.argsort()[::-1][:3]

    print("\nQuery:", query)
    print("-" * 50)

    # Step 7: Display ranked results
    results = []

    for index in top_indices:
        results.append({
            "Matched Text": documents[index],
            "Similarity Score": round(scores[index], 4)
        })

    result_df = pd.DataFrame(results)
    result_df.index = range(1, len(result_df) + 1)
    result_df.index.name = "Rank"

    print(result_df)
