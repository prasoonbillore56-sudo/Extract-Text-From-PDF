import os
from groq import Groq

client = Groq(
    api_key=os.getenv("GROQ_API_KEY"),
)

def chat(prompt):
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        model="llama-3.3-70b-versatile",
    )
    
    return chat_completion.choices[0].message.content


# Example usage
response = chat("Hello! How are you?")
print(response)
