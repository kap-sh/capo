"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#ReplayDestinationFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.arn

ReplayDestinationFilters: TypeAlias = list["capo_cloudwatch_events.types.arn.Arn"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ReplayDestinationFilters) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ReplayDestinationFilters:
    return [item for item in data if item is not None]
