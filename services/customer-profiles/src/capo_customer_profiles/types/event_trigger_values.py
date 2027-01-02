"""Generated from Smithy shape ``com.amazonaws.customerprofiles#EventTriggerValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.string1_to255

EventTriggerValues: TypeAlias = list[
    "capo_customer_profiles.types.string1_to255.string1To255"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EventTriggerValues) -> list:
    return list(value)


def _deserialize_json(data: list) -> EventTriggerValues:
    return [item for item in data if item is not None]
