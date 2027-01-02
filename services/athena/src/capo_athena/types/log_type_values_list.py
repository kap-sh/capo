"""Generated from Smithy shape ``com.amazonaws.athena#LogTypeValuesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.log_type_value

LogTypeValuesList: TypeAlias = list["capo_athena.types.log_type_value.LogTypeValue"]


# --- restJson1 ser/de ---
def _serialize_json(value: LogTypeValuesList) -> list:
    return list(value)


def _deserialize_json(data: list) -> LogTypeValuesList:
    return [item for item in data if item is not None]
