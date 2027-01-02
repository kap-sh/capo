"""Generated from Smithy shape ``com.amazonaws.customerprofiles#EventTriggerDimensions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.event_trigger_dimension

EventTriggerDimensions: TypeAlias = list[
    "capo_customer_profiles.types.event_trigger_dimension.EventTriggerDimension"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EventTriggerDimensions) -> list:
    import capo_customer_profiles.types.event_trigger_dimension

    out: list = []
    for item in value:
        out.append(
            capo_customer_profiles.types.event_trigger_dimension._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> EventTriggerDimensions:
    import capo_customer_profiles.types.event_trigger_dimension

    out: EventTriggerDimensions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.event_trigger_dimension._deserialize_json(item)
        )
    return out
