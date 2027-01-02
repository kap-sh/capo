"""Generated from Smithy shape ``com.amazonaws.clouddirectory#AttributeKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.attribute_key

AttributeKeyList: TypeAlias = list[
    "capo_clouddirectory.types.attribute_key.AttributeKey"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AttributeKeyList) -> list:
    import capo_clouddirectory.types.attribute_key

    out: list = []
    for item in value:
        out.append(capo_clouddirectory.types.attribute_key._serialize_json(item))
    return out
