import sys
sys.path.insert(0, "febeu-chatbot")

import json
import chromadb
from app.rag.embedder import EmbeddingModel
from app.rag.retriever import retriever_knowledge

model = EmbeddingModel()

def load_evaluation_dataset(file_path):
    dataset = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            item = json.loads(line)
            dataset.append(item)
    return dataset

def get_collection():
    client = chromadb.HttpClient(host="chromadb", port=8000)
    collection = client.get_collection(name="febeu_knowledge")
    return collection

if __name__ == "__main__":
    dataset = load_evaluation_dataset("/app/evaluation_dataset.jsonl")
    collection = get_collection()

    question = dataset[0]["question"]
    embedding = model.embedding_query(question)

    result = retriever_knowledge(collection, question, 5)

    documents = result["documents"][0]
    titles = result["metadatas"][0]

    print (question)

    for title, content in zip(titles, documents):
        print("Título:", title["title"])
        print("Conteúdo:", content)
        print("-------------------")