"""Generated from Smithy shape ``com.amazonaws.connect#AttributesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.attribute

AttributesList: TypeAlias = list["capo_connect.types.attribute.Attribute"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AttributesList:
    import capo_connect.types.attribute

    out: AttributesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.attribute._deserialize_json(item))
    return out
