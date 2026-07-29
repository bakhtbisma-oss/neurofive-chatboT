import streamlit as st
import os
import time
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

st.set_page_config(page_title="Nova · Neurofive Solutions", page_icon="◆", layout="centered")

# ---------- Custom theme ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500&family=JetBrains+Mono:wght@400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F3EAE0;
    color: #2E2620;
}

/* Header */
.nova-header {
    display: flex;
    align-items: center;
    gap: 14px;
    padding: 22px 0 6px 0;
    border-bottom: 1px solid #E1D3C1;
    margin-bottom: 18px;
}
.nova-mark {
    display: flex;
    gap: 4px;
    align-items: center;
}
.nova-node {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #2F6F62;
    animation: pulse 2.4s ease-in-out infinite;
}
.nova-node:nth-child(1) { animation-delay: 0s; }
.nova-node:nth-child(2) { animation-delay: 0.3s; background: #C9A227; }
.nova-node:nth-child(3) { animation-delay: 0.6s; }
.nova-node:nth-child(4) { animation-delay: 0.9s; background: #C9A227; }
.nova-node:nth-child(5) { animation-delay: 1.2s; }

@keyframes pulse {
    0%, 100% { opacity: 0.4; transform: scale(1); }
    50% { opacity: 1; transform: scale(1.3); }
}

.nova-title {
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
    font-size: 26px;
    color: #2E2620;
    letter-spacing: -0.3px;
}
.nova-sub {
    font-family: 'JetBrains Mono', monospace;
    font-size: 12.5px;
    color: #8A7A68;
    margin-top: 2px;
    letter-spacing: 0.2px;
}

/* Chat bubbles */
[data-testid="stChatMessage"] {
    background: #FFFFFF;
    border: 1px solid #E7DBCB;
    border-radius: 12px;
    padding: 4px 6px;
    margin-bottom: 10px;
}
[data-testid="stChatMessage"] p {
    color: #2E2620 !important;
}

/* Chat input box */
[data-testid="stChatInput"] {
    background: #F3EAE0;
    border-top: 1px solid #E1D3C1;
}
[data-testid="stChatInput"] textarea {
    background: #FFFFFF !important;
    color: #2E2620 !important;
    border: 1px solid #DDCBB3 !important;
    border-radius: 10px !important;
    font-family: 'Inter', sans-serif;
}
[data-testid="stChatInput"] textarea::placeholder {
    color: #A0937E !important;
    opacity: 1;
}

/* Scrollbar */
::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-thumb { background: #DDCBB3; border-radius: 4px; }

/* Thinking indicator text */
.nova-thinking {
    font-family: 'JetBrains Mono', monospace;
    font-size: 12.5px;
    color: #2F6F62;
}
</style>
""", unsafe_allow_html=True)

# ---------- Header ----------
st.markdown("""
<div class="nova-header">
    <div class="nova-mark">
        <div class="nova-node"></div>
        <div class="nova-node"></div>
        <div class="nova-node"></div>
        <div class="nova-node"></div>
        <div class="nova-node"></div>
    </div>
    <div>
        <div class="nova-title">Nova</div>
        <div class="nova-sub">SUPPORT ASSISTANT · NEUROFIVE SOLUTIONS</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ---------- Chat state ----------
if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({
        "role": "assistant",
        "content": "Hi, I'm Nova — here to help with questions about Neurofive Solutions, "
                    "our internships, and onboarding. What can I help you with?"
    })

for msg in st.session_state.messages:
    avatar = "🔷" if msg["role"] == "assistant" else "🧑"
    with st.chat_message(msg["role"], avatar=avatar):
        st.write(msg["content"])

if prompt := st.chat_input("Message Nova..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🧑"):
        st.write(prompt)

    with st.chat_message("assistant", avatar="🔷"):
        placeholder = st.empty()
        placeholder.markdown('<span class="nova-thinking">● ● ● thinking</span>', unsafe_allow_html=True)
        response = model.generate_content(prompt).text
        placeholder.write(response)

    st.session_state.messages.append({"role": "assistant", "content": response})