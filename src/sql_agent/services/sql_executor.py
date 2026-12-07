from sqlalchemy import text

from sql_agent.database.connection import readonly_engine


def execute_sql(query: str):
    try:
        with readonly_engine.connect() as connection:
            result = connection.execute(text(query))

            rows = result.mappings().all()

            return [dict(row) for row in rows]

    except Exception as error:
        raise RuntimeError(f"SQL execution failed: {error}")
    
