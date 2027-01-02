"""Generated from Smithy shape ``com.amazonaws.athena#SystemTableName``."""

from typing import Literal, TypeAlias, cast

SystemTableName: TypeAlias = Literal["ALL",]


# --- restJson1 ser/de ---
def _serialize_json(value: SystemTableName) -> str:
    return value


def _deserialize_json(data: str) -> SystemTableName:
    return cast(SystemTableName, data)
