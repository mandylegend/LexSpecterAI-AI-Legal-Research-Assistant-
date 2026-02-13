from transformers import pipeline
from utils.prompt import SYSTEM_PROMPT

generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-base",
    max_length=256
)

def generate_answer(question, contexts):
    context_text = "\n".join(contexts)

    prompt = f"""
{SYSTEM_PROMPT}

Legal Text:
{context_text}

Question:
{question}
"""

    result = generator(prompt)[0]["generated_text"]
    return result
