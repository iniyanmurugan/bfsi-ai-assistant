def rag_response(query):

    query = query.lower()

    if "emi" in query:
        with open("rag_docs/emi_policy.txt") as f:
            data = f.read()
        return "According to bank policy:\n" + data

    elif "eligibility" in query or "eligible" in query:
        with open("rag_docs/loan_eligibility.txt") as f:
            data = f.read()
        return "According to bank policy:\n" + data

    elif "interest" in query:
        with open("rag_docs/interest_rates.txt") as f:
            data = f.read()
        return "According to bank policy:\n" + data

    elif "penalty" in query or "missed emi" in query:
        with open("rag_docs/loan_penalties.txt") as f:
            data = f.read()
        return "According to bank policy:\n" + data

    elif "credit score" in query or "cibil" in query:
        with open("rag_docs/credit_score.txt") as f:
            data = f.read()
        return "According to bank policy:\n" + data

    return None


