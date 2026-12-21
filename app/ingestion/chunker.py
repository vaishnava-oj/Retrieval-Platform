
def split_text(documents, chunk_size=500, overlap=50):

    chunks = []

    for document in documents:

        text = document["text"]
        source = document["source"]
        page_number = document["page_number"]

        start = 0

        while start < len(text):

            end = start + chunk_size
            chunk_text = text[start:end]

            if chunk_text.strip():

                chunks.append({
                    "text": chunk_text,
                    "source": source,
                    "page_number": page_number,
                    "chunk_id": len(chunks)
                })

            start += chunk_size - overlap

    return chunks
