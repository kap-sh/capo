"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentResultList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_result

IntentResultList: TypeAlias = list[
    "capo_customer_profiles.types.intent_result.IntentResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntentResultList:
    import capo_customer_profiles.types.intent_result

    out: IntentResultList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_customer_profiles.types.intent_result._deserialize_json(item))
    return out


def _redact_sensitive(value: IntentResultList) -> list[Any]:
    import capo_customer_profiles.types.intent_result

    return [
        capo_customer_profiles.types.intent_result._redact_sensitive(item)
        for item in value
    ]
