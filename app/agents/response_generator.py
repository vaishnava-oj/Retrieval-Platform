def generate_response(question, context):

    if not context:
        return "Sorry, no relevant information was found."

    answer = "Based on the available information:\n"

    answer += "\n".join(context)

    return answer