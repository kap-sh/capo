"""Generated from Smithy shape ``com.amazonaws.clouddirectory#AttributeKeyAndValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.attribute_key_and_value

AttributeKeyAndValueList: TypeAlias = list[
    "capo_clouddirectory.types.attribute_key_and_value.AttributeKeyAndValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AttributeKeyAndValueList) -> list:
    import capo_clouddirectory.types.attribute_key_and_value

    out: list = []
    for item in value:
        out.append(
            capo_clouddirectory.types.attribute_key_and_value._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> AttributeKeyAndValueList:
    import capo_clouddirectory.types.attribute_key_and_value

    out: AttributeKeyAndValueList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_clouddirectory.types.attribute_key_and_value._deserialize_json(item)
        )
    return out
