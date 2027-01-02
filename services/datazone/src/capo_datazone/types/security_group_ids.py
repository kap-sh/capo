"""Generated from Smithy shape ``com.amazonaws.datazone#SecurityGroupIds``."""

from typing import TypeAlias

SecurityGroupIds: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityGroupIds) -> list:
    return list(value)


def _deserialize_json(data: list) -> SecurityGroupIds:
    return [item for item in data if item is not None]
