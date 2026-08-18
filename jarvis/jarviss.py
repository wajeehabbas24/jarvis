from openai import OpenAI
client = OpenAI(api_key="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")
completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a virtual assistant named jarvis skilled in general tasks like alexa and google cloud."},
        {"role": "user", "content": "Compose a poem that explains the concept of recursion in programming."}
    ]
)

print(completion.choices[0].message)