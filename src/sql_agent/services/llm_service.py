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

def get_sql_response(question: str, schema: str):
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages= [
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

                Database Schema:
                {schema}
                """
            },
            {
                'role': 'user',
                'content': question,
            }
        ]
    )
    
    return response.choices[0].message.content


def explain_result(question: str, result: list) -> str:
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": """
                You are an assistant for a banking database.
                Your job is to explain SQL query results clearly.
                Answer the user's question using only the provided database results.
                Do not invent information.
                """
            },
            {
                "role": "user",
                "content": f"""
                Original question: {question}

                Database results: {result}

                Explain these results.
                """
            }
        ],
        temperature=0,
    )

    return response.choices[0].message.content.strip()

