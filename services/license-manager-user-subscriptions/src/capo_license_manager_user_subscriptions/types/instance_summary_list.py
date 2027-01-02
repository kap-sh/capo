"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#InstanceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.instance_summary

InstanceSummaryList: TypeAlias = list[
    "capo_license_manager_user_subscriptions.types.instance_summary.InstanceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InstanceSummaryList:
    import capo_license_manager_user_subscriptions.types.instance_summary

    out: InstanceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager_user_subscriptions.types.instance_summary._deserialize_json(
                item
            )
        )
    return out
