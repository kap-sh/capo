"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_type

IntentTypeList: TypeAlias = list["capo_customer_profiles.types.intent_type.IntentType"]


# --- restJson1 ser/de ---
def _serialize_json(value: IntentTypeList) -> list:
    import capo_customer_profiles.types.intent_type

    out: list = []
    for item in value:
        out.append(capo_customer_profiles.types.intent_type._serialize_json(item))
    return out
