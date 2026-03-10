from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="TinyLlama/TinyLlama-1.1B-Chat-v1.0"
)

def generate_response(query):
    prompt = f"""
You are a banking expert assistant.

Answer the customer's banking question clearly and professionally in 3-5 sentences.

Customer Question: {query}

Professional Answer:
"""

    result = generator(
        prompt,
        max_new_tokens=120,
        temperature=0.3,
        do_sample=True
    )

    # Remove prompt from output
    answer = result[0]["generated_text"].replace(prompt, "").strip()

    return answer