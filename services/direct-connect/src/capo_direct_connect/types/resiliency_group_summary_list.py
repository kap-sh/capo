"""Generated from Smithy shape ``com.amazonaws.directconnect#ResiliencyGroupSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_direct_connect.types.resiliency_group_summary

ResiliencyGroupSummaryList: TypeAlias = list[
    "capo_direct_connect.types.resiliency_group_summary.ResiliencyGroupSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResiliencyGroupSummaryList:
    import capo_direct_connect.types.resiliency_group_summary

    out: ResiliencyGroupSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_direct_connect.types.resiliency_group_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ResiliencyGroupSummaryList:
    import capo_direct_connect.types.resiliency_group_summary

    out: ResiliencyGroupSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_direct_connect.types.resiliency_group_summary._deserialize_cbor(item)
        )
    return out
