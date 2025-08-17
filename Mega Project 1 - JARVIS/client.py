from openai import OpenAI
 
# pip install openai 
# if you saved the key under a different environment variable name, you can do something like:
client = OpenAI(
  api_key="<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>",
)

completion = client.chat.completions.create(
  model="gpt-3.5-turbo",
  messages=[
    {"role": "system", "content": "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google Cloud"},
    {"role": "user", "content": "what is coding"}
  ]
)

print(completion.choices[0].message.content)