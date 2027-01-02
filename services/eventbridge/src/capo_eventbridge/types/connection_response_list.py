"""Generated from Smithy shape ``com.amazonaws.eventbridge#ConnectionResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eventbridge.types.connection

ConnectionResponseList: TypeAlias = list["capo_eventbridge.types.connection.Connection"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConnectionResponseList:
    import capo_eventbridge.types.connection

    out: ConnectionResponseList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eventbridge.types.connection._deserialize_aws_json_1_1(item))
    return out
