"""Generated from Smithy shape ``com.amazonaws.customerprofiles#EventTriggerConditions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.event_trigger_condition

EventTriggerConditions: TypeAlias = list[
    "capo_customer_profiles.types.event_trigger_condition.EventTriggerCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EventTriggerConditions) -> list:
    import capo_customer_profiles.types.event_trigger_condition

    out: list = []
    for item in value:
        out.append(
            capo_customer_profiles.types.event_trigger_condition._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> EventTriggerConditions:
    import capo_customer_profiles.types.event_trigger_condition

    out: EventTriggerConditions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.event_trigger_condition._deserialize_json(item)
        )
    return out
