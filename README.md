# Nova — Neurofive Solutions Support Chatbot

A custom AI chatbot built with a persona-driven system prompt, connected to the Gemini API, with a styled Streamlit chat interface.

Built as part of the Neurofive Solutions AI internship task: connect to a real LLM API, design a system prompt that gives the bot a specific persona, and test that it stays in character.

## What it does

Nova is a support assistant for Neurofive Solutions. It answers questions about Neurofive's services, internships, and onboarding process, and politely redirects when asked something off-topic — instead of behaving like a generic general-purpose assistant.

## Tech stack

- **Python**
- **Google Gemini API** (`gemini-2.5-flash`) via `google-generativeai`
- **Streamlit** for the chat UI
- **python-dotenv** for API key management

## Project structure

```
neurofive-chatbot/
├── app.py          # Streamlit chat app (main entry point)
├── chatbot.py       # CLI version of the chatbot
├── .gitignore
└── README.md
```

## Setup

1. Clone this repo:
   ```bash
   git clone https://github.com/bakhtbisma-oss/neurofive-chatbot.git
   cd neurofive-chatbot
   ```

2. Create and activate an environment (conda example):
   ```bash
   conda create -n neurofive python=3.11 -y
   conda activate neurofive
   ```

3. Install dependencies:
   ```bash
   pip install streamlit google-generativeai python-dotenv
   ```

4. Get a free API key from [Google AI Studio](https://aistudio.google.com), then create a `.env` file in the project root:
   ```
   GEMINI_API_KEY=your_key_here
   ```

5. Run the app:
   ```bash
   streamlit run app.py
   ```

   Or run the CLI version instead:
   ```bash
   python chatbot.py
   ```

## System prompt design

Nova's persona is defined entirely through the system prompt passed to the API:

```
You are Nova, a friendly support assistant for Neurofive Solutions.
- Answer questions about Neurofive's services, internships, and onboarding process.
- Keep responses under 4 sentences unless asked for detail.
- If asked something unrelated to Neurofive or tech support, politely say
  you're focused on Neurofive-related help and offer to redirect them.
- Never make up specific facts about Neurofive you don't know.
```

## Testing

Nova was tested with 5 messages covering normal questions, an off-topic technical request, a completely unrelated question, and a question designed to check whether it invents facts it doesn't know rather than admitting uncertainty.

## Notes

- `.env` is excluded via `.gitignore` — never commit your API key.
- Built by Bisma Bakht for the Neurofive Solutions internship task.