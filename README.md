
# SQL Agent

An AI-powered SQL assistant that allows users to query a PostgreSQL banking database using natural language.

Users can ask questions in plain English and receive human-readable answers generated from actual database records.

## Tech Stack

Python, FastAPI, LangGraph, Groq, PostgreSQL, SQLAlchemy, SQLGlot, Streamlit

## How It Works

1. Users submit natural-language questions through the Streamlit chat interface.
2. FastAPI receives the question and passes it to the SQL Agent.
3. LangGraph orchestrates the workflow.
4. The agent retrieves the database schema and sends it along with the question to Groq.
5. Groq generates a PostgreSQL query.
6. SQLGlot validates the generated query.
7. The query is executed against PostgreSQL using read-only database access.
8. If validation or execution fails, LangGraph retries with error feedback.
9. Groq converts the database results into a natural-language answer.
10. Streamlit displays the answer, generated SQL, and database results.

## Getting Started

### Clone the Repository

```bash
git clone git@github.com:Kanchanbasnet/sql-agent.git
cd sql-agent
```

### Install Dependencies

```bash
uv sync
```

### Configure Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=your_database_url
READONLY_DATABASE_URL=your_readonly_database_url

GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

### Run the Backend

```bash
make dev
```

API documentation: http://127.0.0.1:8000/docs

### Run the Frontend

Open another terminal:

```bash
make frontend
```

Streamlit application: http://localhost:8501
