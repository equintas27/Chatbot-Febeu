from app.database.chromaDb import get_knowledge_collections
from app.rag.gen_embeddings import generate_embeddings

def index_knowledge():

    collection = get_knowledge_collections()

    new_chunks = generate_embeddings()
    print(len(new_chunks))
    ids = []
    texts = []
    embeddings = []
    metadatas = []

    for chunk in new_chunks:
        ids.append(chunk["id"])
        texts.append(chunk["text"])
        embeddings.append(chunk["embeddings"])
        metadatas.append(chunk["metadata"])

    collection.upsert(
        ids=ids,
        documents=texts, 
        embeddings=embeddings,
        metadatas=metadatas
    )

    return collection

