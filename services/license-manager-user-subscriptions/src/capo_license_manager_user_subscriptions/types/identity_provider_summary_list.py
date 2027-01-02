"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#IdentityProviderSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.identity_provider_summary

IdentityProviderSummaryList: TypeAlias = list[
    "capo_license_manager_user_subscriptions.types.identity_provider_summary.IdentityProviderSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IdentityProviderSummaryList:
    import capo_license_manager_user_subscriptions.types.identity_provider_summary

    out: IdentityProviderSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager_user_subscriptions.types.identity_provider_summary._deserialize_json(
                item
            )
        )
    return out
