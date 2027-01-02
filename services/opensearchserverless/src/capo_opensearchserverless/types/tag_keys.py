"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#TagKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.tag_key

TagKeys: TypeAlias = list["capo_opensearchserverless.types.tag_key.TagKey"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagKeys) -> list:
    return list(value)
