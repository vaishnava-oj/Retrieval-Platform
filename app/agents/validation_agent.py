
def validate_response(response, context):

    if not context:
        return "No reliable answer available. No supporting documents were found."

    if not response or not response.strip():
        return "No reliable answer available. The response is empty."

    evidence_text = [
        item.get("text", "").strip()
        for item in context
        if item.get("text", "").strip()
    ]

    if not evidence_text:
        return "No reliable answer available. No valid evidence was found."

    for text in evidence_text:
        if text not in response:
            return "The answer could not be verified against the retrieved evidence."

    return response
