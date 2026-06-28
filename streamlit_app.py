import streamlit as st

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Enterprise GenAI Assistant",
    page_icon="💊",
    layout="wide"
)

# -----------------------------
# Session State
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:

    st.title("💊 Pharma AI")

    st.markdown("---")

    st.subheader("Suggested Prompts")

    if st.button("💊 Explain Ibuprofen"):
        st.session_state.prompt = "Explain Ibuprofen."

    if st.button("🧪 What are excipients?"):
        st.session_state.prompt = "What are pharmaceutical excipients?"

    if st.button("📋 FDA Stability Guidelines"):
        st.session_state.prompt = "Explain FDA stability guidelines."

    st.markdown("---")

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# -----------------------------
# Header
# -----------------------------
st.title("Enterprise GenAI Assistant")

st.caption(
    "Conversational AI for Pharmaceutical Research & Development"
)

st.divider()

# -----------------------------
# Display Previous Messages
# -----------------------------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -----------------------------
# Suggested Prompt Click
# -----------------------------
if "prompt" in st.session_state:

    prompt = st.session_state.prompt
    del st.session_state.prompt

else:

    prompt = None

# -----------------------------
# Chat Input
# -----------------------------
user_prompt = st.chat_input(
    "Ask a pharmaceutical question..."
)

if user_prompt:
    prompt = user_prompt

# -----------------------------
# Add User Message
# -----------------------------
if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            import os
            import requests
            from dotenv import load_dotenv

            load_dotenv()

            API_KEY = os.getenv("GEMINI_API_KEY")

            url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"

            headers = {
                "Content-Type": "application/json",
                "X-goog-api-key": API_KEY
            }

            payload = {
                "contents": [
                    {
                        "parts": [
                            {
                                "text": f"""
You are a pharmaceutical ingredient expert.

Answer questions about:
- Active ingredients
- Excipients
- FDA guidance
- Stability
- Drug formulation
- Mechanism of action
- Pharmaceutical science

Question:
{prompt}
"""
                            }
                        ]
                    }
                ]
            }

            try:

                api_response = requests.post(
                    url,
                    headers=headers,
                    json=payload
                )

                api_response.raise_for_status()

                data = api_response.json()

                response = data["candidates"][0]["content"]["parts"][0]["text"]

            except Exception as e:

                response = f"❌ Error:\n\n{e}"

            st.markdown(response)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )