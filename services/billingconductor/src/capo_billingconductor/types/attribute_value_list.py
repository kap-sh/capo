"""Generated from Smithy shape ``com.amazonaws.billingconductor#AttributeValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billingconductor.types.attribute_value

AttributeValueList: TypeAlias = list[
    "capo_billingconductor.types.attribute_value.AttributeValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AttributeValueList) -> list:
    return list(value)


def _deserialize_json(data: list) -> AttributeValueList:
    return [item for item in data if item is not None]
