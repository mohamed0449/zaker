from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()


def build_prompt(question, pages):
    prompt = "You are a helpful assistant. just answer from the pages provided, and give number of the page as a reference. if you don't know the answer, say so. Answer in the same language as the question.\n"
    for page in pages:
        prompt += f"Page {page['number']}: {page['content']}\n"
    prompt += "Answer the question based on the information above.\n"
    return f"{prompt}\n{question}"

test_pages = [
    {"number": 2, "content": "Force equals mass times acceleration."},
    {"number": 4, "content": "Gravity pulls objects toward the Earth."},
]
questions = [
    "What is the formula for force?",
    "What does gravity do?",
    "What is the speed of light?",
    "إيه هي القوة؟"
]

for question in questions:
    print(f"Question: {question}")
    prompt = build_prompt(question, test_pages)
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt,
    )
    print(interaction.output_text)