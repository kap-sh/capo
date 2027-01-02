"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#InstanceUserSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.instance_user_summary

InstanceUserSummaryList: TypeAlias = list[
    "capo_license_manager_user_subscriptions.types.instance_user_summary.InstanceUserSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InstanceUserSummaryList:
    import capo_license_manager_user_subscriptions.types.instance_user_summary

    out: InstanceUserSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager_user_subscriptions.types.instance_user_summary._deserialize_json(
                item
            )
        )
    return out
