"""Generated from Smithy shape ``com.amazonaws.qbusiness#Subscriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.subscription

Subscriptions: TypeAlias = list["capo_qbusiness.types.subscription.Subscription"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Subscriptions:
    import capo_qbusiness.types.subscription

    out: Subscriptions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.subscription._deserialize_json(item))
    return out
