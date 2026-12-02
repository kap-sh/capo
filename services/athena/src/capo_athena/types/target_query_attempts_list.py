"""Generated from Smithy shape ``com.amazonaws.athena#TargetQueryAttemptsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.query_execution_id

TargetQueryAttemptsList: TypeAlias = list[
    "capo_athena.types.query_execution_id.QueryExecutionId"
]


# --- restJson1 ser/de ---
def serialize_json(value: TargetQueryAttemptsList) -> list:
    return list(value)


def deserialize_json(data: list) -> TargetQueryAttemptsList:
    return [item for item in data if item is not None]
