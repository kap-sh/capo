"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringAlertHistorySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.monitoring_alert_name
    import capo_sagemaker.types.monitoring_alert_status
    import capo_sagemaker.types.monitoring_schedule_name
    import capo_sagemaker.types.timestamp


class MonitoringAlertHistorySummary(TypedDict, closed=True):
    monitoring_schedule_name: NotRequired[
        "capo_sagemaker.types.monitoring_schedule_name.MonitoringScheduleName"
    ]
    """<p>The name of a monitoring schedule.</p>"""
    monitoring_alert_name: NotRequired[
        "capo_sagemaker.types.monitoring_alert_name.MonitoringAlertName"
    ]
    """<p>The name of a monitoring alert.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp that indicates when the first alert transition occurred in an alert history. An alert transition can be from status <code>InAlert</code> to <code>OK</code>, or from <code>OK</code> to <code>InAlert</code>.</p>"""
    alert_status: NotRequired[
        "capo_sagemaker.types.monitoring_alert_status.MonitoringAlertStatus"
    ]
    """<p>The current alert status of an alert.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MonitoringAlertHistorySummary:
    out: MonitoringAlertHistorySummary = {}  # type: ignore[typeddict-item]
    if data.get("MonitoringScheduleName") is not None:
        out["monitoring_schedule_name"] = data["MonitoringScheduleName"]
    if data.get("MonitoringAlertName") is not None:
        out["monitoring_alert_name"] = data["MonitoringAlertName"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("AlertStatus") is not None:
        import capo_sagemaker.types.monitoring_alert_status

        out["alert_status"] = (
            capo_sagemaker.types.monitoring_alert_status._deserialize_aws_json_1_1(
                data["AlertStatus"]
            )
        )
    return out
