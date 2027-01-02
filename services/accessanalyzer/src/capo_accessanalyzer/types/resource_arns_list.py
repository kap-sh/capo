"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#ResourceArnsList``."""

from typing import TypeAlias

ResourceArnsList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceArnsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ResourceArnsList:
    return [item for item in data if item is not None]
