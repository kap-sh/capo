"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#Alarms``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.alarm

Alarms: TypeAlias = list["capo_application_auto_scaling.types.alarm.Alarm"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Alarms:
    import capo_application_auto_scaling.types.alarm

    out: Alarms = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_auto_scaling.types.alarm._deserialize_aws_json_1_1(item)
        )
    return out
