"""Generated from Smithy shape ``com.amazonaws.resourcegroupstaggingapi#GroupBy``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups_tagging_api.types.group_by_attribute

GroupBy: TypeAlias = list[
    "capo_resource_groups_tagging_api.types.group_by_attribute.GroupByAttribute"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GroupBy) -> list:
    import capo_resource_groups_tagging_api.types.group_by_attribute

    out: list = []
    for item in value:
        out.append(
            capo_resource_groups_tagging_api.types.group_by_attribute._serialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GroupBy) -> list:
    import capo_resource_groups_tagging_api.types.group_by_attribute

    out: list = []
    for item in value:
        out.append(
            capo_resource_groups_tagging_api.types.group_by_attribute._serialize_cbor(
                item
            )
        )
    return out
