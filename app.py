import streamlit as st
import ollama

from database import SessionLocal

from models import (
    Conversation,
    Message
)

from rag import extract_pdf_text

st.set_page_config(
    page_title="AI Chatbot"
)

st.title("AI Chatbot")

# PDF Upload
uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

pdf_text = ""

if uploaded_file:

    pdf_text = extract_pdf_text(
        uploaded_file
    )

    st.success("PDF uploaded successfully!")

# DATABASE
db = SessionLocal()

# SESSION STATE
if "conversation_id" not in st.session_state:

    first_conversation = db.query(
        Conversation
    ).first()

    if first_conversation:

        st.session_state.conversation_id = (
            first_conversation.id
        )

# SIDEBAR
with st.sidebar:

    st.title("Conversations")

    if st.button("New Chat"):

        new_conversation = Conversation(
            title="New Chat"
        )

        db.add(new_conversation)
        db.commit()

        st.session_state.conversation_id = (
            new_conversation.id
        )

        st.rerun()

    conversations = db.query(
        Conversation
    ).all()

    for convo in conversations:

        if st.button(f"Chat {convo.id}"):

            st.session_state.conversation_id = (
                convo.id
            )

            st.rerun()

# CURRENT CHAT
conversation_id = (
    st.session_state.conversation_id
)

messages = db.query(Message).filter(
    Message.conversation_id == conversation_id
).all()

# DISPLAY OLD MESSAGES
for msg in messages:

    st.chat_message(
        msg.role
    ).write(msg.message)

# USER INPUT
user_input = st.chat_input(
    "Type your message"
)

if user_input:

    # SHOW USER MESSAGE
    st.chat_message(
        "user"
    ).write(user_input)

    # SAVE USER MESSAGE
    user_message = Message(
        conversation_id=conversation_id,
        role="user",
        message=user_input
    )

    db.add(user_message)
    db.commit()

    # BUILD CHAT HISTORY
    chat_history = []

    messages = db.query(Message).filter(
        Message.conversation_id == conversation_id
    ).all()

    for msg in messages:

        chat_history.append({
            "role": msg.role,
            "content": msg.message
        })

    # PDF CONTEXT
    if pdf_text:

        prompt = f"""
Use the PDF content below to answer the question.

PDF Content:
{pdf_text}

User Question:
{user_input}
"""

        response = ollama.chat(
            model="llama3",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

    else:

        response = ollama.chat(
            model="llama3",
            messages=chat_history
        )

    # AI RESPONSE
    bot_reply = response["message"]["content"]

    st.chat_message(
        "assistant"
    ).write(bot_reply)

    # SAVE AI RESPONSE
    assistant_message = Message(
        conversation_id=conversation_id,
        role="assistant",
        message=bot_reply
    )

    db.add(assistant_message)
    db.commit()