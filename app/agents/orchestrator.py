
from app.agents.query_analyzer import analyze_query
from app.agents.clarification_agent import clarification_agent
from app.agents.retrieval_agent import retrieval_agent
from app.agents.response_generator import generate_response
from app.agents.validation_agent import validate_response


def process_query(question, history=None):

    history = history or []

    analysis = analyze_query(question)

    if analysis["query_type"] == "empty":
        return {
            "answer": "Please enter a question.",
            "query_type": "empty",
            "evidence": [],
            "requires_clarification": False
        }

    refined_question = question.strip()

    # Detect contextual follow-up questions
    lower_question = " ".join(
        question.lower().strip().rstrip("?.!").split()
    )

    follow_up_phrases = [
        "how does it work",
        "how does it works",
        "how it works",
        "explain more",
        "tell me more",
        "what about it",
        "why is it",
        "can you explain",
        "explain that",
        "in more detail",
        "more details",
        "what about that",
        "how does that work"
    ]

    is_follow_up = (
        any(
            lower_question == phrase
            or lower_question.startswith(phrase + " ")
            for phrase in follow_up_phrases
        )
        or lower_question.startswith("how does it")
    )

    if history and is_follow_up:
        last_exchange = history[-1]
        previous_question = last_exchange.get("question", "")

        if previous_question:
            # Retrieve using the previous topic
            refined_question = previous_question

    clarification = clarification_agent(refined_question)

    if clarification["requires_clarification"]:
        return {
            "answer": clarification["clarification_question"],
            "query_type": "ambiguous",
            "classification_confidence": analysis["confidence"],
            "evidence": [],
            "requires_clarification": True
        }

    refined_query = clarification["refined_query"]

    context = retrieval_agent(refined_query)

    response = generate_response(refined_query, context)

    final_answer = validate_response(response, context)

    return {
        "answer": final_answer,
        "query_type": analysis["query_type"],
        "classification_confidence": analysis["confidence"],
        "evidence": context,
        "requires_clarification": False
    }
