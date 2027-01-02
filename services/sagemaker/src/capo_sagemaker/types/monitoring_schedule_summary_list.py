"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringScheduleSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.monitoring_schedule_summary

MonitoringScheduleSummaryList: TypeAlias = list[
    "capo_sagemaker.types.monitoring_schedule_summary.MonitoringScheduleSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MonitoringScheduleSummaryList:
    import capo_sagemaker.types.monitoring_schedule_summary

    out: MonitoringScheduleSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.monitoring_schedule_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
