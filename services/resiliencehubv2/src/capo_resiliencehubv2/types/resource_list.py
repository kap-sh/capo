"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ResourceList``."""

from typing import TypeAlias

ResourceList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ResourceList:
    return [item for item in data if item is not None]
