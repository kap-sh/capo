"""Generated from Smithy shape ``com.amazonaws.resourcegroupstaggingapi#TagFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups_tagging_api.types.tag_filter

TagFilterList: TypeAlias = list[
    "capo_resource_groups_tagging_api.types.tag_filter.TagFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagFilterList) -> list:
    import capo_resource_groups_tagging_api.types.tag_filter

    out: list = []
    for item in value:
        out.append(
            capo_resource_groups_tagging_api.types.tag_filter._serialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagFilterList) -> list:
    import capo_resource_groups_tagging_api.types.tag_filter

    out: list = []
    for item in value:
        out.append(
            capo_resource_groups_tagging_api.types.tag_filter._serialize_cbor(item)
        )
    return out
