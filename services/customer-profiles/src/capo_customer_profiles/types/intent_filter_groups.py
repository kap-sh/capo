"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentFilterGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_filter_group

IntentFilterGroups: TypeAlias = list[
    "capo_customer_profiles.types.intent_filter_group.IntentFilterGroup"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IntentFilterGroups) -> list:
    import capo_customer_profiles.types.intent_filter_group

    out: list = []
    for item in value:
        out.append(
            capo_customer_profiles.types.intent_filter_group._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> IntentFilterGroups:
    import capo_customer_profiles.types.intent_filter_group

    out: IntentFilterGroups = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.intent_filter_group._deserialize_json(item)
        )
    return out
