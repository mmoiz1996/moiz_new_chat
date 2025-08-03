import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI
from dotenv import load_dotenv,find_dotenv

# Load environment variables
load_dotenv(find_dotenv("moiz.env"))
api_key = os.getenv("lubaba")

# Initialize OpenAI client
client = OpenAI(api_key=api_key)

st.title("Conversation Bot")

if "conversation_history" not in st.session_state:
    st.session_state["conversation_history"] = []

conv_history = st.session_state["conversation_history"]

user_input = st.chat_input("Ask something")

if user_input:
    conv_history.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=conv_history
    )

    bot_reply = response.choices[0].message.content
    conv_history.append({"role": "assistant", "content": bot_reply})

    st.chat_message("user").write(user_input)
    st.chat_message("assistant").write(bot_reply)
    
