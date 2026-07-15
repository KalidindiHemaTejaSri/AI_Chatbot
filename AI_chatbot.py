import os
from groq import Groq
from dotenv import load_dotenv
# Load API Key from .env file
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
# Create Groq Client
client = Groq(api_key=api_key)
# Store conversation history
history = [
    {
        "role": "system",
        "content": "You are a friendly AI assistant."
    }
]
print("=" * 50)
print("🤖 AI Chatbot (Groq)")
print("Type 'exit' to quit.")
print("=" * 50)
while True:
    user_input = input("\nYou: ")
    if user_input.lower() == "exit":
        print("Bot: Goodbye! 👋")
        break
    # Store user message
    history.append({
        "role": "user",
        "content": user_input
    })
    # Send entire conversation to Groq
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=history,
        temperature=0.7,
        max_tokens=500
    )
    bot_reply = response.choices[0].message.content
    print("\nBot:", bot_reply)
    # Store AI response
    history.append({
        "role": "assistant",
        "content": bot_reply
    })