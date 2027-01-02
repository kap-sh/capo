"""Generated from Smithy shape ``com.amazonaws.connect#AttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.data_table_attribute

AttributeList: TypeAlias = list[
    "capo_connect.types.data_table_attribute.DataTableAttribute"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AttributeList:
    import capo_connect.types.data_table_attribute

    out: AttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.data_table_attribute._deserialize_json(item))
    return out
