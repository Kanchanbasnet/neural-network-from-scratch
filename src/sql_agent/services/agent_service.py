
from sql_agent.services.llm_service import explain_result, get_sql_response
from sql_agent.services.schema_service import (
    format_database_schema,
    get_database_schema,
)
from sql_agent.services.sql_executor import execute_sql
from sql_agent.services.sql_validator import validate_sql


def run_agent(question:str):
    schema = get_database_schema()
    formatted_schema = format_database_schema(schema)
    
    sql_query = get_sql_response(question, formatted_schema)
    
    if not validate_sql(sql_query):
        raise ValueError("Generated SQL query is invalid or not allowed.")
    
    result = execute_sql(sql_query)
    
    answer = explain_result(question, result)
    
    return {
        "question": question,
        "sql": sql_query,
        "result": result,
        "answer": answer,
    }