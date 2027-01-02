"""Generated from Smithy shape ``com.amazonaws.codecommit#TagKeysList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.tag_key

TagKeysList: TypeAlias = list["capo_codecommit.types.tag_key.TagKey"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagKeysList) -> list:
    return list(value)
