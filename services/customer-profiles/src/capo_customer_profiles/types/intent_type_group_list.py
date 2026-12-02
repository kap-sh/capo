"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentTypeGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_type_group

IntentTypeGroupList: TypeAlias = list[
    "capo_customer_profiles.types.intent_type_group.IntentTypeGroup"
]


# --- restJson1 ser/de ---
def serialize_json(value: IntentTypeGroupList) -> list:
    import capo_customer_profiles.types.intent_type_group

    out: list = []
    for item in value:
        out.append(capo_customer_profiles.types.intent_type_group.serialize_json(item))
    return out


def deserialize_json(data: list) -> IntentTypeGroupList:
    import capo_customer_profiles.types.intent_type_group

    out: IntentTypeGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.intent_type_group.deserialize_json(item)
        )
    return out
