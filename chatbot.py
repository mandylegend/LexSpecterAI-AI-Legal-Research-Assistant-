from retriever import retrieve_law
from generator import generate_answer

def answer_question(question):
    context = retrieve_law(question)
    answer = generate_answer(question, context)
    return answer, context

# original_answer = answer_question("What are the penalties for breach of contract?")
# print("Answer:", original_answer)