import json
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

with open("dataset/alpaca_bfsi_dataset.json") as f:
    dataset = json.load(f)

def search_dataset(query):

    query_embedding = model.encode(query)

    best_score = 0
    best_answer = None

    for item in dataset:

        question = item["input"]
        question_embedding = model.encode(question)

        score = util.cos_sim(query_embedding, question_embedding)

        if score > best_score:
            best_score = score
            best_answer = item["output"]

    if best_score > 0.75:
        return best_answer

    return None