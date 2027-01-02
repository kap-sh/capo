"""Generated from Smithy shape ``com.amazonaws.licensemanager#ConsumedLicenseSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.consumed_license_summary

ConsumedLicenseSummaryList: TypeAlias = list[
    "capo_license_manager.types.consumed_license_summary.ConsumedLicenseSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConsumedLicenseSummaryList:
    import capo_license_manager.types.consumed_license_summary

    out: ConsumedLicenseSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.consumed_license_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
