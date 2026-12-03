from sqlalchemy import inspect

from sql_agent.database.connection import readonly_engine


def get_database_schema():
    inspector = inspect(readonly_engine)
    tables = inspector.get_table_names()
    schema = {}
    for table in tables:
        columns = inspector.get_columns(table)
        primary_keys = inspector.get_pk_constraint(table)
        primary_key_columns = primary_keys.get("constrained_columns") or []
        schema[table] = {
            "columns": [],
            "foreign_keys": []
        }
        for column in columns:
            schema[table]["columns"].append({
                "name": column["name"],
                "type": str(column["type"]),
                "nullable": column["nullable"],
                "primary_key": column["name"] in primary_key_columns
            })
            
        foreign_keys = inspector.get_foreign_keys(table)
        for fk in foreign_keys:
            schema[table]["foreign_keys"].append({
                "columns": fk["constrained_columns"],
                "referred_table": fk["referred_table"],
                "referred_columns": fk["referred_columns"]
                
            })
    return schema


def format_database_schema() -> str:
    formatted_schema = ""
    schema = get_database_schema()

    for table, details in schema.items():
        formatted_schema += f"\nTable: {table}\n"

        for column in details["columns"]:
            formatted_schema += f"- {column['name']}: {column['type']}"

            if column["primary_key"]:
                formatted_schema += " (Primary Key)"

            formatted_schema += "\n"

        for fk in details["foreign_keys"]:
            formatted_schema += (
                f"- Foreign Key: {fk['columns']} "
                f"-> {fk['referred_table']}.{fk['referred_columns']}\n"
            )

    return formatted_schema


