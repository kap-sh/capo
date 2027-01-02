"""Generated from Smithy shape ``com.amazonaws.workdocs#SubscriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workdocs.types.subscription

SubscriptionList: TypeAlias = list["capo_workdocs.types.subscription.Subscription"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SubscriptionList:
    import capo_workdocs.types.subscription

    out: SubscriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workdocs.types.subscription._deserialize_json(item))
    return out
