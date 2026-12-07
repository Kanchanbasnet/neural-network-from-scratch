from sql_agent.services.agent_service import run_agent


def handle_chat(question:str):
    return run_agent(question)