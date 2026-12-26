from datetime import date
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()
MODEL = "gemini-3.1-flash-lite"

# 1. The tool: an ordinary Python function
def get_today():
    return date.today().isoformat()

# 2. The description the model reads
tools = [{
    "type": "function",
    "name": "get_today",
    "description": "Returns today's date. Use it for any question involving today.",
    "parameters": {"type": "object", "properties": {}},
}]

question = input("You: ")
reply = client.interactions.create(model=MODEL, input=question, tools=tools)

# 3. The agent loop
while True:
    calls = [step for step in reply.steps if step.type == "function_call"]
    if not calls:
        break

    results = []
    for call in calls:
        print("  [using tool:", call.name, "]")
        results.append({
            "type": "function_result",
            "name": call.name,
            "call_id": call.id,
            "result": [{"type": "text", "text": get_today()}],
        })

    reply = client.interactions.create(
        model=MODEL, input=results, tools=tools,
        previous_interaction_id=reply.id,
    )

print("Agent:", reply.output_text)