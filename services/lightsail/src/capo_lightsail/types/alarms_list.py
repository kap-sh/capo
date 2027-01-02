"""Generated from Smithy shape ``com.amazonaws.lightsail#AlarmsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.alarm

AlarmsList: TypeAlias = list["capo_lightsail.types.alarm.Alarm"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AlarmsList:
    import capo_lightsail.types.alarm

    out: AlarmsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.alarm._deserialize_aws_json_1_1(item))
    return out
