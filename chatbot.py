import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

SYSTEM_PROMPT = """You are Nova, a friendly support assistant for Neurofive Solutions.
- Answer questions about Neurofive's services, internships, and onboarding process.
- Keep responses under 4 sentences unless asked for detail.
- If asked something unrelated to Neurofive or tech support, politely say
  you're focused on Neurofive-related help and offer to redirect them.
- Never make up specific facts about Neurofive you don't know."""

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    system_instruction=SYSTEM_PROMPT
)

def chat(user_message):
    response = model.generate_content(user_message)
    return response.text

if __name__ == "__main__":
    print("Nova (Neurofive Support Bot) — type 'exit' to quit\n")
    while True:
        msg = input("You: ")
        if msg.lower() == "exit":
            break
        print("Nova:", chat(msg), "\n")