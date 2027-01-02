"""Generated from Smithy shape ``com.amazonaws.groundstation#SecurityGroupIdList``."""

from typing import TypeAlias

SecurityGroupIdList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityGroupIdList) -> list:
    return list(value)


def _deserialize_json(data: list) -> SecurityGroupIdList:
    return [item for item in data if item is not None]
