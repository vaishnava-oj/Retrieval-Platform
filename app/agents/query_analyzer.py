def analyze_query(question):

    question = question.strip()

    if not question:
        return "empty"

    if len(question.split()) <= 3:
        return "simple"

    return "detailed"