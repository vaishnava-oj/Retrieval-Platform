def validate_response(response, context):

    if not response or not context:
        return "No reliable answer available."

    if any(text in response for text in context):
        return response

    return "The answer could not be verified."