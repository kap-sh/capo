"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_type

IntentTypeList: TypeAlias = list["capo_customer_profiles.types.intent_type.IntentType"]


# --- restJson1 ser/de ---
def serialize_json(value: IntentTypeList) -> list:
    import capo_customer_profiles.types.intent_type

    out: list = []
    for item in value:
        out.append(capo_customer_profiles.types.intent_type.serialize_json(item))
    return out


def deserialize_json(data: list) -> IntentTypeList:
    import capo_customer_profiles.types.intent_type

    out: IntentTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_customer_profiles.types.intent_type.deserialize_json(item))
    return out
