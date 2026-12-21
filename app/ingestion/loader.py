
import os
import pymupdf
import docx
import pandas as pd


def load_document(file_path):

    filename = os.path.basename(file_path)
    extension = os.path.splitext(file_path)[1].lower()

    documents = []

    if extension == ".pdf":

        doc = pymupdf.open(file_path)

        for page_number, page in enumerate(doc, start=1):

            text = page.get_text()

            if text.strip():
                documents.append({
                    "text": text,
                    "source": filename,
                    "page_number": page_number
                })

        doc.close()

    elif extension == ".docx":

        document = docx.Document(file_path)

        text = "\n".join(
            para.text for para in document.paragraphs
        )

        documents.append({
            "text": text,
            "source": filename,
            "page_number": None
        })

    elif extension == ".txt":

        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

        documents.append({
            "text": text,
            "source": filename,
            "page_number": None
        })

    elif extension == ".csv":

        df = pd.read_csv(file_path)
        text = df.to_string(index=False)

        documents.append({
            "text": text,
            "source": filename,
            "page_number": None
        })

    else:
        raise ValueError("Unsupported file format")

    return documents
