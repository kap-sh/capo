"""Generated from Smithy shape ``com.amazonaws.iot#SearchableAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.attribute_name

SearchableAttributes: TypeAlias = list["capo_iot.types.attribute_name.AttributeName"]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchableAttributes) -> list:
    return list(value)


def _deserialize_json(data: list) -> SearchableAttributes:
    return [item for item in data if item is not None]
