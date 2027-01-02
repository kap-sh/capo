"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#TabularPropertyValue``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.property_table_value

TabularPropertyValue: TypeAlias = list[
    "capo_iottwinmaker.types.property_table_value.PropertyTableValue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TabularPropertyValue:
    import capo_iottwinmaker.types.property_table_value

    out: TabularPropertyValue = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iottwinmaker.types.property_table_value._deserialize_json(item))
    return out
