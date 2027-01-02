"""Generated from Smithy shape ``com.amazonaws.sagemaker#AutoRollbackAlarms``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.alarm_details

AutoRollbackAlarms: TypeAlias = list["capo_sagemaker.types.alarm_details.AlarmDetails"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AutoRollbackAlarms) -> list:
    import capo_sagemaker.types.alarm_details

    out: list = []
    for item in value:
        out.append(capo_sagemaker.types.alarm_details._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> AutoRollbackAlarms:
    import capo_sagemaker.types.alarm_details

    out: AutoRollbackAlarms = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.alarm_details._deserialize_aws_json_1_1(item))
    return out
