from fastapi import FastAPI

from sql_agent.api.routes.chat import router as chat_router
from sql_agent.api.routes.health import router as health_router

app = FastAPI()

app.include_router(health_router)
app.include_router(chat_router)