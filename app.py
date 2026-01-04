import streamlit as st
from queue_worker import request_queue

st.set_page_config(page_title="Qwen Coding Chat", layout="wide")

st.title("💻 Qwen Coding Chat App")

if "chat" not in st.session_state:
    st.session_state.chat = []

user_input = st.text_area("Ask coding question:", height=150)

def submit():
    messages = [
        {"role": "system", "content": "You are a helpful coding assistant."}
    ]

    for role, content in st.session_state.chat:
        messages.append({"role": role, "content": content})

    messages.append({"role": "user", "content": user_input})

    def callback(response):
        st.session_state.chat.append(("assistant", response))

    st.session_state.chat.append(("user", user_input))
    request_queue.put((messages, callback))

if st.button("Send"):
    submit()

st.divider()

for role, msg in st.session_state.chat:
    if role == "user":
        st.markdown(f"**🧑 You:** {msg}")
    else:
        st.markdown(f"**🤖 Qwen:** {msg}")
