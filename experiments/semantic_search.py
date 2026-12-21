
from FlagEmbedding import BGEM3FlagModel
from sklearn.metrics.pairwise import cosine_similarity

# 1. Load embedding model
model = BGEM3FlagModel(
    "BAAI/bge-m3",
    use_fp16=False
)

# 2. Dataset dokumen
documents = [
    {
        "id": 1,
        "content": "Olahraga secara rutin dapat membantu menjaga kesehatan tubuh dan meningkatkan daya tahan fisik."
    },
    {
        "id": 2,
        "content": "Tidur yang cukup sangat penting untuk menjaga konsentrasi, memulihkan energi, dan kesehatan mental."
    },
    {
        "id": 3,
        "content": "Memasak makanan sendiri di rumah dapat membantu mengontrol bahan makanan dan pengeluaran sehari-hari."
    }
]

# 3. Ambil isi dokumen
document_texts = [
    doc["content"] for doc in documents
]

# 4. Generate embedding dokumen
document_embeddings = model.encode(
    document_texts,
    batch_size=3,
    max_length=512
)["dense_vecs"]

# 5. User query
query = "Apa manfaat tidur yang cukup?"

# 6. Generate embedding query
query_embedding = model.encode(
    [query],
    max_length=512
)["dense_vecs"]

# 7. Hitung cosine similarity
similarities = cosine_similarity(
    query_embedding,
    document_embeddings
)[0]

# 8. Gabungkan hasil dan urutkan
results = []

for doc, similarity in zip(documents, similarities):
    results.append({
        "id": doc["id"],
        "content": doc["content"],
        "similarity": float(similarity)
    })

results = sorted(
    results,
    key=lambda x: x["similarity"],
    reverse=True
)

TOP_K = 2

top_results = results[:TOP_K]

print(f"\n=== TOP {TOP_K} RESULTS ===")

for result in top_results:
    print(f"\nDocument ID: {result['id']}")
    print(f"Content: {result['content']}")
    print(f"Similarity: {result['similarity']:.4f}")

