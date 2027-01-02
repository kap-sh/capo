"""Generated from Smithy shape ``com.amazonaws.shield#SubResourceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_shield.types.sub_resource_summary

SubResourceSummaryList: TypeAlias = list[
    "capo_shield.types.sub_resource_summary.SubResourceSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SubResourceSummaryList:
    import capo_shield.types.sub_resource_summary

    out: SubResourceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_shield.types.sub_resource_summary._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SubResourceSummaryList:
    import capo_shield.types.sub_resource_summary

    out: SubResourceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_shield.types.sub_resource_summary._deserialize_cbor(item))
    return out
