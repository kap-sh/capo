"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#RequiredProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.name

RequiredProperties: TypeAlias = list["capo_iottwinmaker.types.name.Name"]


# --- restJson1 ser/de ---
def _serialize_json(value: RequiredProperties) -> list:
    return list(value)


def _deserialize_json(data: list) -> RequiredProperties:
    return [item for item in data if item is not None]
