from google import genai

client = genai.Client(http_options={"timeout": 60000})

reply = client.interactions.create(
    model="gemini-3.1-flash-lite",
    input="Give me one short, practical learning tip for a Workday Extend developer.",
)
print(reply.output_text)