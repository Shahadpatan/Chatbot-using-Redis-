import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
HF_TOKEN = os.getenv("HF_TOKEN")

# LangChain imports
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import ChatPromptTemplate

# (Optional) Redis Cache
from langchain_redis import RedisSemanticCache
from langchain_core.globals import set_llm_cache
from langchain_huggingface import HuggingFaceEmbeddings

# -------------------------------
# 🔥 Redis Semantic Cache Setup
# -------------------------------
try:
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    set_llm_cache(RedisSemanticCache(
        redis_url="redis://localhost:6379",
        embeddings=embeddings,
        distance_threshold=0.2
    ))
except:
    pass  # If Redis not running, ignore

# -------------------------------
# 🤖 LLM Setup
# -------------------------------
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import os

llm = ChatGroq(
    model="llama-3.1-8b-instant",   # ✅ latest working model
    api_key=os.getenv("GROQ_API_KEY")
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{question}")
])

chain = prompt | llm

response = chain.invoke({"question": "how do i fix a flat tire?"})
print(response.content)


# -------------------------------
# 🧠 Prompt Template
# -------------------------------
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{question}")
])

chain = prompt | llm

# -------------------------------
# 🎨 Streamlit UI
# -------------------------------
st.set_page_config(page_title="Chatbot", page_icon="🤖")
st.title("🤖 AI Chatbot (with Redis Cache)")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Ask something...")

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Get response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = chain.invoke({"question": user_input})
            response = chain.invoke({"question": user_input})
            answer=print(response)
            st.markdown(response.content)

    # Save response
    st.session_state.messages.append({"role": "assistant", "content": answer})