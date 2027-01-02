"""Generated from Smithy shape ``com.amazonaws.fms#ResourceSetSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.resource_set_summary

ResourceSetSummaryList: TypeAlias = list[
    "capo_fms.types.resource_set_summary.ResourceSetSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourceSetSummaryList:
    import capo_fms.types.resource_set_summary

    out: ResourceSetSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.resource_set_summary._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ResourceSetSummaryList:
    import capo_fms.types.resource_set_summary

    out: ResourceSetSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.resource_set_summary._deserialize_cbor(item))
    return out
