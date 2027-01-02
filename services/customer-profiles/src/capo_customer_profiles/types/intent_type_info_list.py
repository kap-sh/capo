"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentTypeInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_type_info

IntentTypeInfoList: TypeAlias = list[
    "capo_customer_profiles.types.intent_type_info.IntentTypeInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntentTypeInfoList:
    import capo_customer_profiles.types.intent_type_info

    out: IntentTypeInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.intent_type_info._deserialize_json(item)
        )
    return out
