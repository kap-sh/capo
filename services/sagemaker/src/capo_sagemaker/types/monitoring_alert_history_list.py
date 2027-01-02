"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringAlertHistoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.monitoring_alert_history_summary

MonitoringAlertHistoryList: TypeAlias = list[
    "capo_sagemaker.types.monitoring_alert_history_summary.MonitoringAlertHistorySummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MonitoringAlertHistoryList:
    import capo_sagemaker.types.monitoring_alert_history_summary

    out: MonitoringAlertHistoryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.monitoring_alert_history_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
