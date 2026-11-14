
import pymupdf
import docx
import pandas as pd


def load_document(file_path):

    if file_path.endswith(".pdf"):
        doc = pymupdf.open(file_path)
        text = ""
        for page in doc:
            text += page.get_text()

    elif file_path.endswith(".docx"):
        document = docx.Document(file_path)
        text = "\n".join(
            para.text for para in document.paragraphs
        )

    elif file_path.endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

    elif file_path.endswith(".csv"):
        df = pd.read_csv(file_path)
        text = df.to_string(index=False)

    else:
        raise ValueError("Unsupported file format")

    return text
