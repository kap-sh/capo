"""Generated from Smithy shape ``com.amazonaws.lightsail#LogEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.log_event

LogEventList: TypeAlias = list["capo_lightsail.types.log_event.LogEvent"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LogEventList:
    import capo_lightsail.types.log_event

    out: LogEventList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.log_event._deserialize_aws_json_1_1(item))
    return out
