import streamlit as st
import requests

# Rasa REST endpoint
RASA_URL = "http://localhost:5005/webhooks/rest/webhook"

# Page config
st.set_page_config(page_title="Hindi Chatbot", page_icon="🤖")

st.title("🤖 Geopolitics (Hindi)")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("अपना सवाल लिखें...")

if user_input:
    # Show user message
    st.chat_message("user").markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Send request to Rasa
    try:
        response = requests.post(
            RASA_URL,
            json={"sender": "user", "message": user_input}
        )

        bot_reply = ""

        if response.status_code == 200:
            data = response.json()
            for r in data:
                if "text" in r:
                    bot_reply += r["text"] + "\n"
        else:
            bot_reply = "⚠️ Server error"

    except Exception as e:
        bot_reply = "❌ Cannot connect to Rasa server"

    # Show bot reply
    st.chat_message("assistant").markdown(bot_reply)
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})