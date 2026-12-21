
def analyze_query(question):
    """Classify a user query and return structured routing information."""

    question = question.strip()

    if not question:
        return {
            "query_type": "empty",
            "confidence": 1.0,
            "route": "stop",
            "requires_clarification": False
        }

    words = question.lower().split()

    comparative_words = [
        "compare", "difference", "versus", "vs",
        "better", "similarities", "advantages"
    ]

    procedural_words = [
        "how", "steps", "procedure", "process",
        "install", "create", "implement", "configure"
    ]

    ambiguous_words = ["it", "this", "that", "they"]

    if any(word in words for word in comparative_words):
        query_type = "comparative"
        confidence = 0.90
        clarification = False

    elif any(word in words for word in procedural_words):
        query_type = "procedural"
        confidence = 0.90
        clarification = False

    elif len(words) <= 2 or (
        words[0] in ambiguous_words
    ):
        query_type = "ambiguous"
        confidence = 0.55
        clarification = True

    else:
        query_type = "factual"
        confidence = 0.85
        clarification = False

    return {
        "query_type": query_type,
        "confidence": confidence,
        "route": "clarification" if clarification else "retrieval",
        "requires_clarification": clarification
    }
