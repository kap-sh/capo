"""Generated from Smithy shape ``com.amazonaws.coda#CapabilityGrantSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.capability_grant_summary

CapabilityGrantSummaryList: TypeAlias = list[
    "capo_coda.types.capability_grant_summary.CapabilityGrantSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> CapabilityGrantSummaryList:
    import capo_coda.types.capability_grant_summary

    out: CapabilityGrantSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_coda.types.capability_grant_summary._deserialize_aws_json_1_0(item)
        )
    return out
