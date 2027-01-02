"""Generated from Smithy shape ``com.amazonaws.licensemanager#EntitlementUsageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.entitlement_usage

EntitlementUsageList: TypeAlias = list[
    "capo_license_manager.types.entitlement_usage.EntitlementUsage"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EntitlementUsageList:
    import capo_license_manager.types.entitlement_usage

    out: EntitlementUsageList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.entitlement_usage._deserialize_aws_json_1_1(item)
        )
    return out
