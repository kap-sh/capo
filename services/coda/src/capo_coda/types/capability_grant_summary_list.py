"""Generated from Smithy shape ``com.amazonaws.coda#CapabilityGrantSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.capability_grant_summary

CapabilityGrantSummaryList: TypeAlias = list[
    "capo_coda.types.capability_grant_summary.CapabilityGrantSummary"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CapabilityGrantSummaryList) -> list:
    import capo_coda.types.capability_grant_summary

    out: list = []
    for item in value:
        out.append(
            capo_coda.types.capability_grant_summary.serialize_aws_json_1_0(item)
        )
    return out


def deserialize_aws_json_1_0(data: list) -> CapabilityGrantSummaryList:
    import capo_coda.types.capability_grant_summary

    out: CapabilityGrantSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_coda.types.capability_grant_summary.deserialize_aws_json_1_0(item)
        )
    return out
