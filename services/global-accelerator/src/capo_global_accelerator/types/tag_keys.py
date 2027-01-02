"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#TagKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.tag_key

TagKeys: TypeAlias = list["capo_global_accelerator.types.tag_key.TagKey"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagKeys) -> list:
    return list(value)
