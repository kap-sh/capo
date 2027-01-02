"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#PropertyNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.name

PropertyNames: TypeAlias = list["capo_iottwinmaker.types.name.Name"]


# --- restJson1 ser/de ---
def _serialize_json(value: PropertyNames) -> list:
    return list(value)


def _deserialize_json(data: list) -> PropertyNames:
    return [item for item in data if item is not None]
