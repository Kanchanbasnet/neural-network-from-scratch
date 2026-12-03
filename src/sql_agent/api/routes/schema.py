from fastapi import APIRouter

from sql_agent.services.schema_service import format_database_schema

router = APIRouter(prefix="/schema", tags=["Schema"])

router = APIRouter()

@router.get('/schema')
def get_schema():
    return format_database_schema()