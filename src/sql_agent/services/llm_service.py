import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()



GROQ_API_KEY=os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is not set in the environent variables.")

if not GROQ_MODEL:
    raise ValueError("GROQ_MODEL is not set in the environment variables.")

client = Groq(api_key=GROQ_API_KEY)

def get_sql_response(question: str, schema: str, error: str | None = None):
    user_content = question
    if error:
        user_content += f"""

Your previous SQL query failed with this error:
{error}

Please write a corrected SQL query."""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": f"""
                You are an expert PostgreSQL query generator.

                Your task is to generate SQL queries based on the user's question
                and the provided database schema.

                Rules:
                1. Generate PostgreSQL-compatible SQL.
                2. Use only tables and columns available in the schema.
                3. Generate only read-only SELECT queries.
                4. Never generate INSERT, UPDATE, DELETE, DROP, ALTER or CREATE.
                5. Use correct JOIN conditions based on foreign keys.
                6. Return only the SQL query without markdown formatting
                or explanations.
                7. Never ignore a condition from the question and never invent columns.
                8. If the question cannot be answered using the schema,
                return exactly: CANNOT_ANSWER

                Database Schema:
                {schema}
                """
            },
            {
                "role": "user",
                "content": user_content,
            }
        ]
    )

    return response.choices[0].message.content


def explain_result(question: str, sql: str, result: list) -> str:
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": """
                You are a friendly assistant for a bank.
                Answer the question in simple words, like talking to a normal person.
                Do not mention SQL, queries, tables or databases.
                Use only the data given. Do not invent anything.
                Keep the answer short.
                """
            },
            {
                "role": "user",
                "content": f"""
                Original question: {question}

                SQL that was executed: {sql}

                Database results: {result}

                """
            }
        ],
        temperature=0,
    )

    return response.choices[0].message.content.strip()

