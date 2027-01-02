"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringAlertSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.monitoring_alert_summary

MonitoringAlertSummaryList: TypeAlias = list[
    "capo_sagemaker.types.monitoring_alert_summary.MonitoringAlertSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MonitoringAlertSummaryList:
    import capo_sagemaker.types.monitoring_alert_summary

    out: MonitoringAlertSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.monitoring_alert_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
