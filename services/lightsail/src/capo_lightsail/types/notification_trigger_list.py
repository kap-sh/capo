"""Generated from Smithy shape ``com.amazonaws.lightsail#NotificationTriggerList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.alarm_state

NotificationTriggerList: TypeAlias = list["capo_lightsail.types.alarm_state.AlarmState"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NotificationTriggerList) -> list:
    import capo_lightsail.types.alarm_state

    out: list = []
    for item in value:
        out.append(capo_lightsail.types.alarm_state._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> NotificationTriggerList:
    import capo_lightsail.types.alarm_state

    out: NotificationTriggerList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.alarm_state._deserialize_aws_json_1_1(item))
    return out
