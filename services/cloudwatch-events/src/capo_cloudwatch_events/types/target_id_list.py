"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#TargetIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.target_id

TargetIdList: TypeAlias = list["capo_cloudwatch_events.types.target_id.TargetId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TargetIdList) -> list:
    return list(value)
