from fastapi import FastAPI

from sql_agent.api.routes.health import router as health_router
from sql_agent.api.routes.schema import router as schema_router

app = FastAPI()

app.include_router(health_router)
app.include_router(schema_router)