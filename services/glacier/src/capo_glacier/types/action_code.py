"""Generated from Smithy shape ``com.amazonaws.glacier#ActionCode``."""

from typing import Literal, TypeAlias, cast

ActionCode: TypeAlias = Literal[
    "ArchiveRetrieval",
    "InventoryRetrieval",
    "Select",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ActionCode:
    return cast(ActionCode, data)
