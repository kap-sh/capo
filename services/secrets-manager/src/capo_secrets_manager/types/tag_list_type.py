"""Generated from Smithy shape ``com.amazonaws.secretsmanager#TagListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_secrets_manager.types.tag

TagListType: TypeAlias = list["capo_secrets_manager.types.tag.Tag"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagListType) -> list:
    import capo_secrets_manager.types.tag

    out: list = []
    for item in value:
        out.append(capo_secrets_manager.types.tag._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> TagListType:
    import capo_secrets_manager.types.tag

    out: TagListType = []
    for item in data:
        if item is None:
            continue
        out.append(capo_secrets_manager.types.tag._deserialize_aws_json_1_1(item))
    return out
