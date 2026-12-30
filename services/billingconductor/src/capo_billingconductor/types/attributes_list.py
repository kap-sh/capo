"""Generated from Smithy shape ``com.amazonaws.billingconductor#AttributesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billingconductor.types.attribute

AttributesList: TypeAlias = list["capo_billingconductor.types.attribute.Attribute"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AttributesList:
    import capo_billingconductor.types.attribute

    out: AttributesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_billingconductor.types.attribute.deserialize_json(item))
    return out
