from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

previous_id = None   # nothing to remember yet

while True:
    question = input("\nYou: ").strip()
    if not question:
        continue          # nothing typed, ask again
    if question.lower() == "exit":
        break

    reply = client.interactions.create(
        model="gemini-3.1-flash-lite",
        system_instruction="You are a Workday Extend mentor. Keep answers short.",
        input=question,
        previous_interaction_id=previous_id,
    )
    previous_id = reply.id
    print("\nMentor:", reply.output_text)