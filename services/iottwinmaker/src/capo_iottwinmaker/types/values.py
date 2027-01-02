"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#Values``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.property_value

Values: TypeAlias = list["capo_iottwinmaker.types.property_value.PropertyValue"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Values:
    import capo_iottwinmaker.types.property_value

    out: Values = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iottwinmaker.types.property_value._deserialize_json(item))
    return out
