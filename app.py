import streamlit as st
import os
import google.generativeai as genai

# Configuration
st.set_page_config(page_title="Intelligent Customer Support AI", layout="centered")

# Initialize Knowledge Base automatically
if "knowledge_base" not in st.session_state:
    st.session_state["knowledge_base"] = ""
    files_to_load = ["faq_billing_policy.txt", "it_security_guide.txt"]
    
    content = ""
    for file_name in files_to_load:
        if os.path.exists(file_name):
            with open(file_name, "r", encoding="utf-8") as f:
                content += f.read() + "\n"
    st.session_state["knowledge_base"] = content

st.title("Customer Support AI Assistant")

# Chat History
if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []

for message in st.session_state["chat_history"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat Input
if user_query := st.chat_input("Ask a question about billing or security..."):
    st.session_state["chat_history"].append({"role": "user", "content": user_query})
    with st.chat_message("user"):
        st.markdown(user_query)

    # RAG Prompt with Guardrails
    rag_prompt = f"""
    You are a corporate support assistant. Answer ONLY using the Knowledge Base provided below.
    If the answer is not in the text, respond exactly with "I don't know".
    
    KNOWLEDGE BASE:
    {st.session_state["knowledge_base"]}
    
    USER QUESTION: {user_query}
    """

    with st.chat_message("assistant"):
        try:
            # Note: Replace with your actual key if needed, or set as environment variable
            genai.configure(api_key="PASTE_YOUR_API_KEY_HERE")
            model = genai.GenerativeModel("gemini-1.5-flash-latest")
            response = model.generate_content(rag_prompt)
            answer = response.text
        except Exception as e:
            answer = "I don't know (System Error: API Key or Connection issue)."
            
        st.markdown(answer)
        st.session_state["chat_history"].append({"role": "assistant", "content": answer})