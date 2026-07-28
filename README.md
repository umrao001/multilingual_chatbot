# 🌍 Multilingual Multimodal AI Chatbot

An intelligent **Multilingual Multimodal AI Chatbot** built using **Python, Streamlit, and Google Gemini 2.5 Flash**. The chatbot supports natural language conversations, automatic language detection, image understanding, and is designed to be extended with PDF Question Answering (RAG) and AI image generation.

---

## 📌 Project Overview

This project demonstrates the implementation of an AI-powered chatbot capable of interacting with users in multiple languages while processing different types of input such as text, images, and documents.

The application is designed with a modular architecture, making it easy to extend with additional AI capabilities and maintain over time.

---

## ✨ Features

### ✅ Implemented

- 🤖 AI-powered conversational chatbot
- 🌍 Automatic multilingual language detection
- 💬 Context-aware conversations using Google Gemini
- 🖥️ Modern Streamlit interface
- 📁 Modular project architecture
- 🔐 Secure API key management using environment variables

### 🚧 Upcoming Features

- 🖼️ Image understanding and visual question answering
- 🎨 AI image generation
- 📄 PDF Question Answering using Retrieval-Augmented Generation (RAG)
- 💾 Conversation memory
- 🌐 Web search integration
- 🌙 Dark / Light mode
- 📊 Chat history management

---

# 🏗️ Project Structure

```
multilingual_chatbot/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── services/
│   ├── gemini_service.py
│   ├── language_service.py
│   ├── image_service.py
│   ├── image_generation_service.py
│   ├── rag_service.py
│   └── chat_service.py
│
├── utils/
│   ├── helpers.py
│   ├── prompt_templates.py
│   └── theme.py
│
├── uploads/
├── vector_store/
├── assets/
└── data/
```

---

# ⚙️ Technologies Used

### Programming Language

- Python 3.11

### AI & Machine Learning

- Google Gemini 2.5 Flash
- Google Generative AI SDK
- LangDetect

### Frameworks

- Streamlit

### Libraries

- Pillow
- PyPDF2
- FAISS
- Sentence Transformers
- LangChain
- NumPy
- Pandas
- Python Dotenv

---

# 🚀 Installation

## Clone the repository

```bash
git clone https://github.com/umrao001/multilingual_chatbot.git
```

## Move into the project

```bash
cd multilingual_chatbot
```

## Create a virtual environment

```bash
python3.11 -m venv .venv
```

## Activate the virtual environment

### macOS/Linux

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

## Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

---

# 🎯 Supported Languages

- 🇬🇧 English
- 🇮🇳 Hindi
- 🇫🇷 French
- 🇪🇸 Spanish

The chatbot automatically detects the user's language and generates responses in the same language.

---

# 📸 Screenshots

### Home Screen

> *(Add screenshot here)*

---

### Chat Interface

> *(Add screenshot here)*

---

### Image Understanding

> *(Add screenshot here)*

---

### PDF Question Answering

> *(Add screenshot here)*

---

# 📈 Future Improvements

- Voice interaction
- Speech-to-Text
- Text-to-Speech
- OCR support
- AI Agent workflows
- Multi-file RAG
- Authentication
- Cloud deployment
- Docker support

---

# 📚 Learning Objectives

This project demonstrates practical implementation of:

- Generative AI
- Prompt Engineering
- Multilingual NLP
- Multimodal AI
- Retrieval-Augmented Generation (RAG)
- Streamlit Development
- Modular Python Architecture

---

# 👨‍💻 Author

**Pranjal Umrao**

GitHub: https://github.com/umrao001


