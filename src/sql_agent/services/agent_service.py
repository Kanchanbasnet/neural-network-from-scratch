from typing import Any, Optional, TypedDict

from langgraph.graph import END, START, StateGraph

from sql_agent.services.llm_service import explain_result, get_sql_response
from sql_agent.services.schema_service import (
    format_database_schema,
    get_database_schema,
)
from sql_agent.services.sql_executor import execute_sql
from sql_agent.services.sql_validator import validate_sql

MAX_ATTEMPTS = 3


class AgentState(TypedDict, total=False):
    question: str
    schema: str
    sql: str
    is_valid: bool
    result: Any
    answer: str
    error: Optional[str]
    attempts: int


def get_schema_node(state: AgentState):
    schema = get_database_schema()
    return {"schema": format_database_schema(schema), "attempts": 0}

def generate_sql_node(state: AgentState):
    sql = get_sql_response(
        state["question"],
        state["schema"],
        error=state.get("error"),
    )
    print(f"Attempt {state['attempts'] + 1}: {sql}")
    return {"sql": sql, "attempts": state["attempts"] + 1}





def validate_sql_node(state: AgentState):
    if validate_sql(state["sql"]):
        return {"is_valid": True, "error": None}
    return {"is_valid": False, "error": "The SQL query is not allowed."}

def execute_sql_node(state: AgentState):
    try:
        return {"result": execute_sql(state["sql"]), "error": None}
    except Exception as e:
        print(f"Error: {e}")
        return {"error": str(e)}





def explain_node(state: AgentState):
    return {"answer": explain_result(state["question"], state["sql"], state["result"])}


def failed_node(state: AgentState):
    return {"answer": f"Sorry, I could not create a working query. Last error: {state['error']}"}


def route_after_validation(state: AgentState):
    if state["is_valid"]:
        return "execute_sql"
    if state["attempts"] < MAX_ATTEMPTS:
        return "generate_sql"  
    return "failed"


def route_after_execution(state: AgentState):
    if not state.get("error"):
        return "explain"
    if state["attempts"] < MAX_ATTEMPTS:
        return "generate_sql"  
    return "failed"

def cannot_answer_node(state: AgentState):
    return {
        "sql": "",
        "answer": "Sorry, the database does not have the information needed for this question.",
    }


def route_after_generation(state: AgentState):
    if "CANNOT_ANSWER" in state["sql"]:
        return "cannot_answer"
    return "validate_sql"


builder = StateGraph(AgentState)

builder.add_node("get_schema", get_schema_node)
builder.add_node("generate_sql", generate_sql_node)
builder.add_node("validate_sql", validate_sql_node)
builder.add_node("execute_sql", execute_sql_node)
builder.add_node("explain", explain_node)
builder.add_node("failed", failed_node)
builder.add_node("cannot_answer", cannot_answer_node)

builder.add_edge(START, "get_schema")
builder.add_edge("get_schema", "generate_sql")
builder.add_conditional_edges(
    "generate_sql",
    route_after_generation,
    {"cannot_answer": "cannot_answer", "validate_sql": "validate_sql"},
)
builder.add_conditional_edges(
    "validate_sql",
    route_after_validation,
    {
        "execute_sql": "execute_sql",
        "generate_sql": "generate_sql",
        "failed": "failed",
    },
)
builder.add_conditional_edges(
    "execute_sql",
    route_after_execution,
    {
        "explain": "explain",
        "generate_sql": "generate_sql",
        "failed": "failed",
    },
)

builder.add_edge("cannot_answer", END)
builder.add_edge("explain", END)
builder.add_edge("failed", END)


graph = builder.compile()

def run_agent(question: str):
    final_state = graph.invoke({"question": question})
    return {
        "question": question,
        "sql": final_state.get("sql"),
        "result": final_state.get("result") or [],
        "answer": final_state["answer"],
    }