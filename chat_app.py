import streamlit as st
import random


def get_mock_reply(user_message):
    original_message = user_message.strip()
    text = original_message.lower()

    greetings = ["hello", "hi", "hey", "good morning", "good evening"]
    farewells = ["bye", "goodbye", "see you", "thanks", "thank you"]
    help_words = ["help", "support", "explain", "problem", "issue"]
    python_words = ["python", "code", "function", "error", "bug"]
    daily_life_words = ["study", "homework", "exam", "school", "university", "work", "job", "time", "plan", "schedule"]
    question_words = ["what", "why", "how", "when", "where", "can", "do", "does", "is", "are"]

    if not original_message:
        return "Please type a message so I can respond."

    if any(word in text for word in greetings):
        return random.choice([
            "Hello! How can I help you today?",
            "Hi there! What would you like to talk about?",
            "Hey! I am here to reply."
        ])

    elif any(word in text for word in farewells):
        return random.choice([
            "Goodbye! It was nice chatting with you.",
            "Thanks for chatting. See you next time!",
            "You're welcome! Have a great day."
        ])

    elif any(word in text for word in daily_life_words):
        return random.choice([
            "Try making a simple plan and start with one step.",
            "Set your priorities, then focus on the most important task.",
            "Break it into small steps so it feels easier."
        ])

    elif any(word in text for word in python_words):
        return "This seems related to Python or coding."

    elif any(word in text for word in help_words):
        return (
            "I can help by giving a simple explanation, clear steps, "
            "or a small example."
        )

    elif text.endswith("?") or text.split()[0] in question_words:
        return random.choice([
            "Good question! I would start by breaking it into simple parts.",
            "That is a good question. Let’s think about it step by step.",
            "Good question! The best way is to focus on the main idea first."
        ])

    return random.choice([
        f"I received your message: '{original_message}'. Can you tell me more?",
        f"Interesting. You mentioned: '{original_message}'. What would you like to do next?",
        "I understand your message."
    ])


st.title("Chat-Hala")

st.write("Hi, how can I help you today?")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Type your message here...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    reply = get_mock_reply(prompt)

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    with st.chat_message("assistant"):
        st.write(reply)