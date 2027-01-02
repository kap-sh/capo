"""Generated from Smithy shape ``com.amazonaws.licensemanagerlinuxsubscriptions#RegisteredSubscriptionProviderList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager_linux_subscriptions.types.registered_subscription_provider

RegisteredSubscriptionProviderList: TypeAlias = list[
    "capo_license_manager_linux_subscriptions.types.registered_subscription_provider.RegisteredSubscriptionProvider"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RegisteredSubscriptionProviderList:
    import capo_license_manager_linux_subscriptions.types.registered_subscription_provider

    out: RegisteredSubscriptionProviderList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager_linux_subscriptions.types.registered_subscription_provider._deserialize_json(
                item
            )
        )
    return out
