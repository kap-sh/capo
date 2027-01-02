"""Generated from Smithy shape ``com.amazonaws.resourcegroupstaggingapi#TagKeyFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups_tagging_api.types.tag_key

TagKeyFilterList: TypeAlias = list[
    "capo_resource_groups_tagging_api.types.tag_key.TagKey"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagKeyFilterList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagKeyFilterList) -> list:
    return list(value)
