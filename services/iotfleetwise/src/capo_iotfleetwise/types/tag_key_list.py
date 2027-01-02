"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotfleetwise.types.tag_key

TagKeyList: TypeAlias = list["capo_iotfleetwise.types.tag_key.TagKey"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagKeyList) -> list:
    return list(value)
