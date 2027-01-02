"""Generated from Smithy shape ``com.amazonaws.secretsmanager#TagKeyListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_secrets_manager.types.tag_key_type

TagKeyListType: TypeAlias = list["capo_secrets_manager.types.tag_key_type.TagKeyType"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagKeyListType) -> list:
    return list(value)
