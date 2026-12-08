dev:
	uv run uvicorn sql_agent.main:app --reload

frontend:
	uv run streamlit run streamlit_app.py