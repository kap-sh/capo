"""Generated from Smithy shape ``com.amazonaws.cloudtrail#TagsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.tag

TagsList: TypeAlias = list["capo_cloudtrail.types.tag.Tag"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagsList) -> list:
    import capo_cloudtrail.types.tag

    out: list = []
    for item in value:
        out.append(capo_cloudtrail.types.tag._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> TagsList:
    import capo_cloudtrail.types.tag

    out: TagsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudtrail.types.tag._deserialize_aws_json_1_1(item))
    return out
