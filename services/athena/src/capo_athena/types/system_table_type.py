"""Generated from Smithy shape ``com.amazonaws.athena#SystemTableType``."""

from typing import Literal, TypeAlias, cast

SystemTableType: TypeAlias = Literal["QUERY_EXECUTIONS",]


# --- restJson1 ser/de ---
def serialize_json(value: SystemTableType) -> str:
    return value


def deserialize_json(data: str) -> SystemTableType:
    return cast(SystemTableType, data)
