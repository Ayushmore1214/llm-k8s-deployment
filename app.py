import streamlit as st
import requests
import json

st.set_page_config(page_title="K8s LLM Bot", page_icon="🤖")
st.title("🤖 DrDroid Assignment: K8s LLM Chat")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask your K8s-hosted LLM..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        # We target localhost because we will port-forward the K8s service
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": "tinyllama", "prompt": prompt, "stream": False},
            timeout=60
        )
        
        if response.status_code == 200:
            answer = response.json().get("response", "No response field found.")
        else:
            answer = f"Error: Received status code {response.status_code}"
            
    except Exception as e:
        answer = f"Connection Error: {str(e)}"

    with st.chat_message("assistant"):
        st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})