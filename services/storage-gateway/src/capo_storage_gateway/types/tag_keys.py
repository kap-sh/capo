"""Generated from Smithy shape ``com.amazonaws.storagegateway#TagKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.tag_key

TagKeys: TypeAlias = list["capo_storage_gateway.types.tag_key.TagKey"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagKeys) -> list:
    return list(value)
