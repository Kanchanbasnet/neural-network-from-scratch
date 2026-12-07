import sqlglot
from sqlglot import expressions as exp


def validate_sql(query: str) -> bool:
    if not query or not query.strip():
        return False

    try:
        statements = sqlglot.parse(query, read="postgres")

        if len(statements) != 1 or statements[0] is None:
            return False

        statement = statements[0]

        return isinstance(statement, exp.Select)

    except sqlglot.errors.ParseError:
        return False


