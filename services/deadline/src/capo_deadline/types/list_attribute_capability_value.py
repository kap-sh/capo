"""Generated from Smithy shape ``com.amazonaws.deadline#ListAttributeCapabilityValue``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.attribute_capability_value

ListAttributeCapabilityValue: TypeAlias = list[
    "capo_deadline.types.attribute_capability_value.AttributeCapabilityValue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListAttributeCapabilityValue:
    return [item for item in data if item is not None]
