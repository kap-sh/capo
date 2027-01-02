"""Generated from Smithy shape ``com.amazonaws.ssm#KeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.tag_key

KeyList: TypeAlias = list["capo_ssm.types.tag_key.TagKey"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: KeyList) -> list:
    return list(value)
