
conversation_history = {}

def get_history(conversation_id):
    return conversation_history.get(conversation_id, [])

def save_message(conversation_id, question, answer):
    if conversation_id not in conversation_history:
        conversation_history[conversation_id] = []

    conversation_history[conversation_id].append({
        "question": question,
        "answer": answer
    })

    # Keep the latest 5 conversation turns
    conversation_history[conversation_id] = (
        conversation_history[conversation_id][-5:]
    )
