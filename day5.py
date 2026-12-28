from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

# history = [
#     {"role": "User", "content": "My name is Ali. I study physics."},
#     {"role": "Assistant", "content": "Nice to meet you, Ali!"},
#     {"role": "User", "content": "What is my name?"},
# ]
history = []

def build_chat(history):
    text = ""
    for message in history:
        role = message["role"]
        content = message["content"]
        text += f"{role}: {content}\n"
    return text

while True:
    user_input=input("Enter your message (or type 'exit' to quit): ")
    if user_input.lower() == 'exit':
        break
    history.append({"role": "User", "content": user_input})
    prompt = build_chat(history)
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt,
    )
    history.append({"role": "Assistant", "content": interaction.output_text})
    print(f"Assistant: {interaction.output_text}")
