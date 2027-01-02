"""Generated from Smithy shape ``com.amazonaws.qapps#DependencyList``."""

from typing import TypeAlias

DependencyList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DependencyList:
    return [item for item in data if item is not None]
