"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#TagFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.tag_filter_value

TagFilterValues: TypeAlias = list[
    "capo_cloudwatch_logs.types.tag_filter_value.TagFilterValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagFilterValues) -> list:
    return list(value)
