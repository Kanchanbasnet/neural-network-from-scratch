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

def get_response(schema):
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
                'content': 'Show me the top 5 customers by total account balance.',
            }
        ]
    )
    
    return response.choices[0].message.content

if __name__ == "__main__":
    from sql_agent.services.schema_service import format_database_schema
    schema = format_database_schema()
    response = get_response(schema)
    print("generated SQL:")
    print(response)
    

