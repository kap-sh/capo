"""Generated from Smithy shape ``com.amazonaws.coda#CapabilitySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.capability_summary

CapabilitySummaryList: TypeAlias = list[
    "capo_coda.types.capability_summary.CapabilitySummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> CapabilitySummaryList:
    import capo_coda.types.capability_summary

    out: CapabilitySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_coda.types.capability_summary._deserialize_aws_json_1_0(item))
    return out
