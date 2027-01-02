"""Generated from Smithy shape ``com.amazonaws.swf#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_swf.types.tag

TagList: TypeAlias = list["capo_swf.types.tag.Tag"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> TagList:
    return [item for item in data if item is not None]
