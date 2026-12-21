
from core.database import SessionLocal
from modules.documents.models.models_document import Document
from modules.documents.models.models_document_chunk import DocumentChunk

db = SessionLocal()

try:
    # 1. Membuat document
    document = Document(
        filename="test-firewall.pdf",
        file_path="uploads/test-firewall.pdf",
        file_type="application/pdf",
        file_size=1024,
    )

    # 2. Membuat chunks melalui relationship
    chunk_1 = DocumentChunk(
        chunk_index=0,
        content="Firewall merupakan sistem keamanan jaringan.",
        embedding=[0.1] * 1024,
    )

    chunk_2 = DocumentChunk(
        chunk_index=1,
        content="Firewall digunakan untuk mengontrol lalu lintas jaringan.",
        embedding=[0.2] * 1024,
    )

    # Hubungkan chunks ke document
    document.chunks.append(chunk_1)
    document.chunks.append(chunk_2)

    # 3. Simpan ke database
    db.add(document)
    db.commit()
    db.refresh(document)

    print("Document ID:", document.id)

    # 4. Test relationship
    print("Total chunks:", len(document.chunks))

    for chunk in document.chunks:
        print(
            f"Chunk {chunk.chunk_index}: {chunk.content}"
        )

    retrieved_chunk = (
        db.query(DocumentChunk)
        .filter(
            DocumentChunk.document_id == document.id,
            DocumentChunk.chunk_index == 0
        )
        .first()
    )

    if retrieved_chunk:    
        print("\n--- Reverse Relationship Test ---")
        print("Chunk content:", retrieved_chunk.content    )
        print("Parent document:", retrieved_chunk.document.filename)
        print("Parent document ID:", retrieved_chunk.document.id)

except Exception as e:
    db.rollback()
    print("Error:", e)

finally:
    db.close()
