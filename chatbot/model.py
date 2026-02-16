from transformers import pipeline

chatbot_pipeline = pipeline(
    "text2text-generation",
    model="google/flan-t5-base"   # Better than mt5-small
)

def generate_response(message):
    prompt = f"""
You are a professional AI customer support chatbot.
Respond clearly and politely.

User: {message}
Assistant:
"""

    result = chatbot_pipeline(
        prompt,
        max_length=150,
        temperature=0.7,
        do_sample=True
    )

    return result[0]["generated_text"].strip()
