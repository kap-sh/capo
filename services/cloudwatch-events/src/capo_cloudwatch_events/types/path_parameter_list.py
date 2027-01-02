"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#PathParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.path_parameter

PathParameterList: TypeAlias = list[
    "capo_cloudwatch_events.types.path_parameter.PathParameter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PathParameterList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> PathParameterList:
    return [item for item in data if item is not None]
