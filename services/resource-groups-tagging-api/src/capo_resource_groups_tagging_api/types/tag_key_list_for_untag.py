"""Generated from Smithy shape ``com.amazonaws.resourcegroupstaggingapi#TagKeyListForUntag``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups_tagging_api.types.tag_key

TagKeyListForUntag: TypeAlias = list[
    "capo_resource_groups_tagging_api.types.tag_key.TagKey"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagKeyListForUntag) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagKeyListForUntag) -> list:
    return list(value)
