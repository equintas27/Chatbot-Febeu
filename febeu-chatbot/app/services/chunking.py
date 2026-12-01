from pathlib import Path
from app.services.tokenizer import TextTokenizer
from app.services.aux_chunking import split_content, group_content

def read_document():
    document = Path("/app/knowledge_base/FEBEU_ENTERPRISE.md")
    try:
        content = document.read_text(encoding="utf-8")
    except OSError as error:
        raise RuntimeError("ERROR! ao ler o arquivo")
    return content


def create_chunk(sections: list, chunk_size: int, overlap: int):
    
    text_tokenizer = TextTokenizer()
    
    chunks = []

    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Parâmetros de chunking inválidos.")
    
    id_chunk = 0
    
    for section in sections:
        
        original_text = section["content"]

        splitted_content = split_content(original_text)

        grouped_content = group_content(splitted_content, chunk_size, text_tokenizer)

        for content in grouped_content:
            tokens = text_tokenizer.Tokenizer(
                content,
                add_special_tokens=False
            )
            chunk = {
                "id" : str(id_chunk),
                 "text": f"{section['title']}\n\n{section['content']}",
                 "metadata":
                 {
                     "title": section["title"],
                     "source": "FEBEU_ENTERPRISE.md",
                    "length_token": len(tokens["input_ids"]) 
                 }
             }
            chunks.append(chunk)
            id_chunk += 1

    return chunks




