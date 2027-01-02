"""Generated from Smithy shape ``com.amazonaws.resourcegroupstaggingapi#SummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups_tagging_api.types.summary

SummaryList: TypeAlias = list["capo_resource_groups_tagging_api.types.summary.Summary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SummaryList:
    import capo_resource_groups_tagging_api.types.summary

    out: SummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resource_groups_tagging_api.types.summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SummaryList:
    import capo_resource_groups_tagging_api.types.summary

    out: SummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resource_groups_tagging_api.types.summary._deserialize_cbor(item)
        )
    return out
