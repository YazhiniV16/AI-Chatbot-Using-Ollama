
import streamlit as st
import ollama

# Configure the chatbot page
st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖"
)

st.title("My First AI Chatbot 🤖")
st.write("Ask me anything!")

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous conversation
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Get user input
user_input = st.chat_input("Type your question here...")

if user_input:

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    try:

        # Send conversation to Ollama
        response = ollama.chat(
            model="qwen2.5:3b",
            messages=st.session_state.messages
        )

        # Extract AI response
        bot_response = response["message"]["content"]

        # Save AI response
        st.session_state.messages.append({
            "role": "assistant",
            "content": bot_response
        })

        # Display AI response
        with st.chat_message("assistant"):
            st.markdown(bot_response)

    except Exception as error:
        st.error(f"Error: {error}")
