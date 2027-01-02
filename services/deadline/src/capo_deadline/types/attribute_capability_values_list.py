"""Generated from Smithy shape ``com.amazonaws.deadline#AttributeCapabilityValuesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.attribute_capability_value

AttributeCapabilityValuesList: TypeAlias = list[
    "capo_deadline.types.attribute_capability_value.AttributeCapabilityValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AttributeCapabilityValuesList) -> list:
    return list(value)


def _deserialize_json(data: list) -> AttributeCapabilityValuesList:
    return [item for item in data if item is not None]
