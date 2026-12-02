"""Generated from Smithy shape ``com.amazonaws.appmonetization#SubscriptionGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.subscription_group

SubscriptionGroupList: TypeAlias = list[
    "capo_appmonetization.types.subscription_group.SubscriptionGroup"
]


# --- restJson1 ser/de ---
def serialize_json(value: SubscriptionGroupList) -> list:
    import capo_appmonetization.types.subscription_group

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.subscription_group.serialize_json(item))
    return out


def deserialize_json(data: list) -> SubscriptionGroupList:
    import capo_appmonetization.types.subscription_group

    out: SubscriptionGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.subscription_group.deserialize_json(item))
    return out
