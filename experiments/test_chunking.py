
documents = [
    "Olahraga secara rutin dapat membantu menjaga kesehatan tubuh.",
    "Olahraga juga meningkatkan daya tahan fisik.",
    "Tidur yang cukup membantu memulihkan energi.",
    "Tidur dapat meningkatkan konsentrasi.",
    "Pola makan sehat membantu menjaga metabolisme tubuh."
]

CHUNK_SIZE = 3
CHUNK_OVERLAP = 1

chunks = []

step = CHUNK_SIZE - CHUNK_OVERLAP

for i in range(0, len(documents), step):
    chunk = documents[i:i + CHUNK_SIZE]

    if not chunk:
        break

    chunks.append(chunk)

    if i + CHUNK_SIZE >= len(documents):
        break

for index, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {index}:")

    for sentence in chunk:
        print(f"- {sentence}")
