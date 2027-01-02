"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#ProductUserSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.product_user_summary

ProductUserSummaryList: TypeAlias = list[
    "capo_license_manager_user_subscriptions.types.product_user_summary.ProductUserSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProductUserSummaryList:
    import capo_license_manager_user_subscriptions.types.product_user_summary

    out: ProductUserSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager_user_subscriptions.types.product_user_summary._deserialize_json(
                item
            )
        )
    return out
