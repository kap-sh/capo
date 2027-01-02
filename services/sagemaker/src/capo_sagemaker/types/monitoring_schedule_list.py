"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringScheduleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.monitoring_schedule

MonitoringScheduleList: TypeAlias = list[
    "capo_sagemaker.types.monitoring_schedule.MonitoringSchedule"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MonitoringScheduleList:
    import capo_sagemaker.types.monitoring_schedule

    out: MonitoringScheduleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.monitoring_schedule._deserialize_aws_json_1_1(item)
        )
    return out
