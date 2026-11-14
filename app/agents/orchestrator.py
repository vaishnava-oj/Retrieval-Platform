from app.agents.query_analyzer import analyze_query
from app.agents.retrieval_agent import retrieval_agent
from app.agents.response_generator import generate_response
from app.agents.validation_agent import validate_response


def process_query(question):

    # Step 1: Analyze the question
    query_type = analyze_query(question)

    if query_type == "empty":
        return "Please enter a question."

    # Step 2: Retrieve relevant information
    context = retrieval_agent(question)

    # Step 3: Generate an answer
    response = generate_response(question, context)

    # Step 4: Validate the answer
    final_answer = validate_response(response, context)

    return final_answer