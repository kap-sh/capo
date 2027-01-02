"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.tag_key

TagList: TypeAlias = list["capo_cloudwatch_logs.types.tag_key.TagKey"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagList) -> list:
    return list(value)
