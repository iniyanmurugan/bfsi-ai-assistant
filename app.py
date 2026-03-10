from src.similarity_search import search_dataset
from src.slm_model import generate_response
from src.rag_layer import rag_response

print("BFSI AI Assistant Ready")

while True:

    query = input("User: ")

    # Security Guardrails
    blocked_terms = ["account balance", "password", "otp", "pin"]

    if any(term in query.lower() for term in blocked_terms):
        print("Bot: I cannot access or process sensitive banking information.")
        continue

    dataset_answer = search_dataset(query)

    if dataset_answer:
        print("Bot:", dataset_answer)
        continue

    rag = rag_response(query)

    if rag:
        print("Bot:", rag)
        continue

    ai_answer = generate_response(query)

    print("Bot:", ai_answer)