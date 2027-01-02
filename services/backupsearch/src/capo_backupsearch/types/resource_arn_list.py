"""Generated from Smithy shape ``com.amazonaws.backupsearch#ResourceArnList``."""

from typing import TypeAlias

ResourceArnList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceArnList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ResourceArnList:
    return [item for item in data if item is not None]
