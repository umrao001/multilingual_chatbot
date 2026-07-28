import streamlit as st
from services.gemini_service import GeminiService

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Multilingual Multimodal Chatbot",
    page_icon="🤖",
    layout="wide"
)

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    st.title("🤖 AI Chatbot")

    st.markdown("---")

    st.subheader("Language")

    st.selectbox(
        "Preferred Language",
        [
            "Auto Detect",
            "English",
            "Hindi",
            "French",
            "Spanish"
        ]
    )

    st.markdown("---")

    uploaded_image = st.file_uploader(
        "Upload Image",
        type=["png", "jpg", "jpeg"]
    )

    uploaded_pdf = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

# -----------------------------
# Title
# -----------------------------
st.title("🌍 Multilingual Multimodal Chatbot")

st.caption(
    "Powered by Gemini 2.5 Flash"
)

# -----------------------------
# Chat History
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -----------------------------
# Gemini
# -----------------------------
gemini = GeminiService()

# -----------------------------
# User Input
# -----------------------------
prompt = st.chat_input(
    "Ask me anything..."
)

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    response = gemini.generate_text(prompt)

    with st.chat_message("assistant"):
        st.markdown(response)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )