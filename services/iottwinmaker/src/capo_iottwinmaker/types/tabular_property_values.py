"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#TabularPropertyValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.tabular_property_value

TabularPropertyValues: TypeAlias = list[
    "capo_iottwinmaker.types.tabular_property_value.TabularPropertyValue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TabularPropertyValues:
    import capo_iottwinmaker.types.tabular_property_value

    out: TabularPropertyValues = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iottwinmaker.types.tabular_property_value._deserialize_json(item)
        )
    return out
