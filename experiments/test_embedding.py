from FlagEmbedding import BGEM3FlagModel
from sklearn.metrics.pairwise import cosine_similarity

# Load model
model = BGEM3FlagModel(
    "BAAI/bge-m3",
    use_fp16=False
)

# Sample text
texts = [
    "Firewall adalah sistem keamanan jaringan.",
    "Firewall digunakan untuk mengontrol lalu lintas jaringan.",
    "Python adalah bahasa pemrograman."
]

# # Generate embeddings
output = model.encode(
    texts,
    batch_size=3,
    max_length=512
)

vectors = output["dense_vecs"]

# Display results
for text, vector in zip(texts, vectors):
    print(f"\nText: {text}")
    print(f"Vector dimension: {len(vector)}")
    print(f"First 5 values: {vector[:5]}")

similarities = cosine_similarity(vectors)

print("\n=== COSINE SIMILARITY ===")

for i in range(len(texts)):
    for j in range(i + 1, len(texts)):
        print(
            f"\n{texts[i]}\n"
            f"vs\n"
            f"{texts[j]}\n"
            f"Similarity: {similarities[i][j]:.4f}"
        )