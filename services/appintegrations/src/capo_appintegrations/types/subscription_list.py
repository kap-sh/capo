"""Generated from Smithy shape ``com.amazonaws.appintegrations#SubscriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appintegrations.types.subscription

SubscriptionList: TypeAlias = list[
    "capo_appintegrations.types.subscription.Subscription"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SubscriptionList) -> list:
    import capo_appintegrations.types.subscription

    out: list = []
    for item in value:
        out.append(capo_appintegrations.types.subscription._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SubscriptionList:
    import capo_appintegrations.types.subscription

    out: SubscriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appintegrations.types.subscription._deserialize_json(item))
    return out
