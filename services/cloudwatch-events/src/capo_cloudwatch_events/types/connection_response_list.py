"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#ConnectionResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.connection

ConnectionResponseList: TypeAlias = list[
    "capo_cloudwatch_events.types.connection.Connection"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConnectionResponseList:
    import capo_cloudwatch_events.types.connection

    out: ConnectionResponseList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_events.types.connection._deserialize_aws_json_1_1(item)
        )
    return out
