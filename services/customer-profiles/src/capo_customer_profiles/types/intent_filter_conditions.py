"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentFilterConditions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_filter_condition

IntentFilterConditions: TypeAlias = list[
    "capo_customer_profiles.types.intent_filter_condition.IntentFilterCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IntentFilterConditions) -> list:
    import capo_customer_profiles.types.intent_filter_condition

    out: list = []
    for item in value:
        out.append(
            capo_customer_profiles.types.intent_filter_condition._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> IntentFilterConditions:
    import capo_customer_profiles.types.intent_filter_condition

    out: IntentFilterConditions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.intent_filter_condition._deserialize_json(item)
        )
    return out
