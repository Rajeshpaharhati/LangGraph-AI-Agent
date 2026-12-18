# setup UI with streamlit(model provider, model,system prompt, query)



import streamlit as st
import os
import requests
from requests import RequestException

st.set_page_config(page_title="LangGraph Agent UI", layout="centered")
st.title("AI Chatbot Agents")
st.write("Create and Interact with the AI Agents!")

system_prompt=st.text_area("Define your AI Agent: ", height=70, placeholder="Type your system prompt here...")

MODEL_NAMES_GROQ = ["openai/gpt-oss-120b","openai/gpt-oss-20b"]
MODEL_NAMES_OPENAI = ["gpt-6.2-astra","gpt-6.1-sol"]

provider=st.radio("Select Provider:", ("Groq", "OpenAI"))

if provider == "Groq":
    selected_model = st.selectbox("Select Groq Model:", MODEL_NAMES_GROQ)
elif provider == "OpenAI":
    selected_model = st.selectbox("Select OpenAI Model:", MODEL_NAMES_OPENAI)
else:
    raise ValueError(f"Unsupported provider: {provider}")



allow_web_search=st.checkbox("Allow Web Search")

user_query=st.text_area("Enter your query: ", height=150, placeholder="Ask Anything!")

API_URL=os.getenv("AI_AGENT_API_URL", "http://127.0.0.1:9999/chat")


if st.button("Ask Agent!"):
    if user_query.strip():
        #Step2: Connect with backend via URL
        payload={
            "model_name": selected_model,
            "model_provider": provider,
            "system_prompt": system_prompt,
            "messages": [user_query],
            "allow_search": allow_web_search
        }

        try:
            response=requests.post(API_URL, json=payload, timeout=60)
        except RequestException as exc:
            st.error(
                "Could not connect to the AI Agent backend at "
                f"{API_URL}. Start it with `python backend.py` and try again."
            )
            st.caption(str(exc))
            st.stop()

        if response.status_code == 200:
            response_data = response.json()
            if "error" in response_data:
                st.error(response_data["error"])
            else:
                st.subheader("Agent Response")
                st.markdown(response_data)
        else:
            try:
                error_detail = response.json().get("detail", response.text)
            except ValueError:
                error_detail = response.text
            st.error(f"Request failed ({response.status_code}): {error_detail}")
