# 🤖 AI Chatbot with Redis Cache

## 📌 Overview

This project is an AI chatbot built using **Streamlit**, **LangChain**, and **Groq API**, with **Redis Semantic Cache** for faster responses.

---

## 🚀 Features

* Interactive chatbot UI
* Fast LLM responses using Groq
* Redis semantic caching
* Chat history memory
* Environment-based API key management

---

## 🛠️ Tech Stack

* Python
* Streamlit
* LangChain
* Groq API
* Redis
* HuggingFace Embeddings

---

## ⚙️ Setup

### 1. Clone Repo

```bash
git clone <your-repo-link>
cd project
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Add Environment Variables

Create `.env` file:

```
GROQ_API_KEY=your_key
HF_TOKEN=your_token
```

### 4. Run App

```bash
streamlit run app.py
```

---

## 🧠 How It Works

1. User enters query
2. Redis checks for similar cached response
3. If found → return instantly ⚡
4. Else → query Groq LLM
5. Store response in cache

---

## 📌 Example

**Input:**
"hi"

**Output:**
"Hello! How can I help you today?"

---

## ⚠️ Notes

* Redis must be running locally
* Uses model: `llama-3.1-8b-instant`
* Keep API keys secure

---

## 🔮 Future Scope

* Add RAG (PDF Q&A)
* Deploy on cloud
* Multi-user support

---

## 👨‍💻 Author

AI/ML Project using modern LLM stack.
