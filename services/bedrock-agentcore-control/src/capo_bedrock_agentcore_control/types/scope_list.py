"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ScopeList``."""

from typing import TypeAlias

ScopeList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: ScopeList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ScopeList:
    return [item for item in data if item is not None]
