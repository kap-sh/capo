"""Generated from Smithy shape ``com.amazonaws.resourcegroupstaggingapi#TagValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups_tagging_api.types.tag_value

TagValueList: TypeAlias = list[
    "capo_resource_groups_tagging_api.types.tag_value.TagValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagValueList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagValueList) -> list:
    return list(value)
