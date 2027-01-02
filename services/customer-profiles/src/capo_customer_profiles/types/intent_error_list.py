"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_error

IntentErrorList: TypeAlias = list[
    "capo_customer_profiles.types.intent_error.IntentError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntentErrorList:
    import capo_customer_profiles.types.intent_error

    out: IntentErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_customer_profiles.types.intent_error._deserialize_json(item))
    return out
