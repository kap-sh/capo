"""Generated from Smithy shape ``com.amazonaws.appmonetization#SubscriptionRecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.subscription

SubscriptionRecordList: TypeAlias = list[
    "capo_appmonetization.types.subscription.Subscription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SubscriptionRecordList:
    import capo_appmonetization.types.subscription

    out: SubscriptionRecordList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.subscription._deserialize_json(item))
    return out
