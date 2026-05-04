# Chat-Hala

Chat-Hala is a simple ChatGPT-style chat application built with Streamlit in Python.

## Features

- Uses Streamlit chat components: `st.chat_message` and `st.chat_input`
- Stores chat history using `st.session_state.messages`
- Generates local rule-based mock replies
- Does not use any external LLM or API

## How to run

```bash
pip install streamlit
streamlit run chat_app.py
