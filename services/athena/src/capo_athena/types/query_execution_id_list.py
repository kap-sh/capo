"""Generated from Smithy shape ``com.amazonaws.athena#QueryExecutionIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.query_execution_id

QueryExecutionIdList: TypeAlias = list[
    "capo_athena.types.query_execution_id.QueryExecutionId"
]


# --- restJson1 ser/de ---
def serialize_json(value: QueryExecutionIdList) -> list:
    return list(value)


def deserialize_json(data: list) -> QueryExecutionIdList:
    return [item for item in data if item is not None]
