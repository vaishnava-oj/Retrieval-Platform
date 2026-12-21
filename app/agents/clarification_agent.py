
def clarification_agent(question):

    if not question or not question.strip():
        return {
            "requires_clarification": True,
            "clarification_question": "Please enter your question.",
            "refined_query": None
        }

    words = question.lower().split()

    ambiguous_words = ["this", "that", "it", "they", "these", "those"]

    if len(words) <= 2 or words[0] in ambiguous_words:

        return {
            "requires_clarification": True,
            "clarification_question": (
                "Could you please provide more details "
                "so I can understand your question?"
            ),
            "refined_query": None
        }

    return {
        "requires_clarification": False,
        "clarification_question": None,
        "refined_query": question.strip()
    }
