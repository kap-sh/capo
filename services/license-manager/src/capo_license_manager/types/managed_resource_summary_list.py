"""Generated from Smithy shape ``com.amazonaws.licensemanager#ManagedResourceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.managed_resource_summary

ManagedResourceSummaryList: TypeAlias = list[
    "capo_license_manager.types.managed_resource_summary.ManagedResourceSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ManagedResourceSummaryList:
    import capo_license_manager.types.managed_resource_summary

    out: ManagedResourceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.managed_resource_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
