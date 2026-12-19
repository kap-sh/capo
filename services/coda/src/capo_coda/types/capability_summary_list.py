"""Generated from Smithy shape ``com.amazonaws.coda#CapabilitySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.capability_summary

CapabilitySummaryList: TypeAlias = list[
    "capo_coda.types.capability_summary.CapabilitySummary"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CapabilitySummaryList) -> list:
    import capo_coda.types.capability_summary

    out: list = []
    for item in value:
        out.append(capo_coda.types.capability_summary.serialize_aws_json_1_0(item))
    return out


def deserialize_aws_json_1_0(data: list) -> CapabilitySummaryList:
    import capo_coda.types.capability_summary

    out: CapabilitySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_coda.types.capability_summary.deserialize_aws_json_1_0(item))
    return out
