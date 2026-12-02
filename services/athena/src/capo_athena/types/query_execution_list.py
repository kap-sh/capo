"""Generated from Smithy shape ``com.amazonaws.athena#QueryExecutionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.query_execution

QueryExecutionList: TypeAlias = list["capo_athena.types.query_execution.QueryExecution"]


# --- restJson1 ser/de ---
def serialize_json(value: QueryExecutionList) -> list:
    import capo_athena.types.query_execution

    out: list = []
    for item in value:
        out.append(capo_athena.types.query_execution.serialize_json(item))
    return out


def deserialize_json(data: list) -> QueryExecutionList:
    import capo_athena.types.query_execution

    out: QueryExecutionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.query_execution.deserialize_json(item))
    return out
