"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#PropertyValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.property_value_history

PropertyValueList: TypeAlias = list[
    "capo_iottwinmaker.types.property_value_history.PropertyValueHistory"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PropertyValueList:
    import capo_iottwinmaker.types.property_value_history

    out: PropertyValueList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iottwinmaker.types.property_value_history._deserialize_json(item)
        )
    return out
