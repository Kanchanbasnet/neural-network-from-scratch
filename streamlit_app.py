
import os

import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# API configuration
API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000/chat/"
)

# Page configuration
st.set_page_config(
    page_title="SQL Agent",
    page_icon="🗄️",
    layout="wide",
)

# Application title
st.title("🗄️ SQL Agent")
st.caption("Ask questions about your banking database in plain English.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Function to communicate with FastAPI
def send_message(question: str):

    response = requests.post(
        API_URL,
        json={"question": question},
        timeout=120,
    )

    response.raise_for_status()

    return response.json()


# Sidebar
with st.sidebar:
    st.header("SQL Agent")

    st.write("Ask questions about your banking database.")

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.caption("Powered by FastAPI, LangGraph, Groq and PostgreSQL.")


# Display previous conversation
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        # Display SQL and database results
        if message["role"] == "assistant" and "sql" in message:

            with st.expander("Generated SQL"):
                st.code(message["sql"], language="sql")

            with st.expander("Database Results"):
                st.json(message["result"])


# Chat input

st.markdown("### Try asking")

suggested_questions = [
    "Show me the top 5 customers by account balance.",
    "Which customer has the most accounts?",
    "How many transactions are in the database?",
    "Show me customers who have loans.",
]

cols = st.columns(2)

for i, question in enumerate(suggested_questions):
    with cols[i % 2]:
        if st.button(question, use_container_width=True):
            st.session_state.pending_question = question
            st.rerun()
            
            
question = st.chat_input(
    "Ask something about your banking database..."
)

if "pending_question" in st.session_state:
    question = st.session_state.pop("pending_question")

if question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question,
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Get response from FastAPI
    with st.chat_message("assistant"):

        with st.spinner("Analyzing your question..."):

            try:
                data = send_message(question)

                answer = data["answer"]

                st.markdown(answer)

                with st.expander("Generated SQL"):
                    st.code(data["sql"], language="sql")

                with st.expander("Database Results"):
                    st.dataframe(data["result"], use_container_width=True)

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sql": data["sql"],
                    "result": data["result"],
                })

            except requests.exceptions.ConnectionError:
                error_message = (
                    "Could not connect to the FastAPI backend. "
                    "Please make sure the backend is running."
                )

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message,
                })

            except requests.exceptions.Timeout:
                error_message = (
                    "The request timed out. Please try again."
                )

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message,
                })

            except requests.exceptions.HTTPError as error:
                try:
                    detail = error.response.json().get(
                        "detail", "Backend request failed."
                    )
                except ValueError:
                    detail = "Backend request failed."

                st.error(detail)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": str(detail),
                })

            except Exception as error:
                error_message = f"Unexpected error: {error}"

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message,
                })
