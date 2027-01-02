"""Generated from Smithy shape ``com.amazonaws.licensemanagerlinuxsubscriptions#SubscriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager_linux_subscriptions.types.subscription

SubscriptionList: TypeAlias = list[
    "capo_license_manager_linux_subscriptions.types.subscription.Subscription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SubscriptionList:
    import capo_license_manager_linux_subscriptions.types.subscription

    out: SubscriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager_linux_subscriptions.types.subscription._deserialize_json(
                item
            )
        )
    return out
