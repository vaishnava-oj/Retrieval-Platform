from app.retrieval.retriever import retrieve_documents


def retrieval_agent(question):

    results = retrieve_documents(question)

    return results