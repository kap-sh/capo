"""Generated from Smithy shape ``com.amazonaws.connecthealth#SubscriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connecthealth.types.subscription_description

SubscriptionList: TypeAlias = list[
    "capo_connecthealth.types.subscription_description.SubscriptionDescription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SubscriptionList:
    import capo_connecthealth.types.subscription_description

    out: SubscriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connecthealth.types.subscription_description._deserialize_json(item)
        )
    return out
