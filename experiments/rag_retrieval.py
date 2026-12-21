
from FlagEmbedding import BGEM3FlagModel
from sklearn.metrics.pairwise import cosine_similarity


# ==========================================
# 1. CONFIGURATION
# ==========================================

CHUNK_SIZE = 3
CHUNK_OVERLAP = 1
TOP_K = 2


# ==========================================
# 2. DOCUMENT DATASET
# ==========================================

documents = [
    {
        "id": 1,
        "content": [
            "Olahraga secara rutin dapat membantu menjaga kesehatan tubuh.",
            "Olahraga juga meningkatkan daya tahan fisik.",
            "Tidur yang cukup membantu memulihkan energi.",
            "Tidur dapat meningkatkan konsentrasi.",
            "Pola makan sehat membantu menjaga metabolisme tubuh."
        ]
    }
]


# ==========================================
# 3. CHUNKING
# ==========================================

chunks = []

step = CHUNK_SIZE - CHUNK_OVERLAP

for document in documents:

    sentences = document["content"]

    for i in range(0, len(sentences), step):

        chunk_sentences = sentences[i:i + CHUNK_SIZE]

        if not chunk_sentences:
            break

        chunks.append({
            "document_id": document["id"],
            "chunk_id": len(chunks) + 1,
            "content": " ".join(chunk_sentences)
        })

        if i + CHUNK_SIZE >= len(sentences):
            break


# ==========================================
# 4. LOAD EMBEDDING MODEL
# ==========================================

model = BGEM3FlagModel(
    "BAAI/bge-m3",
    use_fp16=False
)


# ==========================================
# 5. GENERATE CHUNK EMBEDDINGS
# ==========================================

chunk_texts = [
    chunk["content"] for chunk in chunks
]

chunk_embeddings = model.encode(
    chunk_texts,
    batch_size=3,
    max_length=512
)["dense_vecs"]


# ==========================================
# 6. USER QUERY
# ==========================================

query = "Apa manfaat tidur yang cukup?"

query_embedding = model.encode(
    [query],
    max_length=512
)["dense_vecs"]


# ==========================================
# 7. CALCULATE SIMILARITY
# ==========================================

similarities = cosine_similarity(
    query_embedding,
    chunk_embeddings
)[0]


# ==========================================
# 8. RANKING
# ==========================================

results = []

for chunk, similarity in zip(chunks, similarities):

    results.append({
        "document_id": chunk["document_id"],
        "chunk_id": chunk["chunk_id"],
        "content": chunk["content"],
        "similarity": float(similarity)
    })

results = sorted(
    results,
    key=lambda x: x["similarity"],
    reverse=True
)


# ==========================================
# 9. TOP-K RETRIEVAL
# ==========================================

top_results = results[:TOP_K]


# ==========================================
# 10. DISPLAY RESULTS
# ==========================================

print(f"\nQuery: {query}")

print("\n=== ALL SEARCH RESULTS ===")

for result in results:
    print(f"\nChunk ID: {result['chunk_id']}")
    print(f"Content: {result['content']}")
    print(f"Similarity: {result['similarity']:.4f}")


print(f"\n=== TOP {TOP_K} RESULTS ===")

for result in top_results:
    print(f"\nChunk ID: {result['chunk_id']}")
    print(f"Content: {result['content']}")
    print(f"Similarity: {result['similarity']:.4f}")
