"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringAlertSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.monitoring_alert_actions
    import capo_sagemaker.types.monitoring_alert_name
    import capo_sagemaker.types.monitoring_alert_status
    import capo_sagemaker.types.monitoring_datapoints_to_alert
    import capo_sagemaker.types.monitoring_evaluation_period
    import capo_sagemaker.types.timestamp


class MonitoringAlertSummary(TypedDict, closed=True):
    monitoring_alert_name: NotRequired[
        "capo_sagemaker.types.monitoring_alert_name.MonitoringAlertName"
    ]
    """<p>The name of a monitoring alert.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp that indicates when a monitor alert was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp that indicates when a monitor alert was last updated.</p>"""
    alert_status: NotRequired[
        "capo_sagemaker.types.monitoring_alert_status.MonitoringAlertStatus"
    ]
    """<p>The current status of an alert.</p>"""
    datapoints_to_alert: NotRequired[
        "capo_sagemaker.types.monitoring_datapoints_to_alert.MonitoringDatapointsToAlert"
    ]
    """<p>Within <code>EvaluationPeriod</code>, how many execution failures will raise an alert.</p>"""
    evaluation_period: NotRequired[
        "capo_sagemaker.types.monitoring_evaluation_period.MonitoringEvaluationPeriod"
    ]
    """<p>The number of most recent monitoring executions to consider when evaluating alert status.</p>"""
    actions: NotRequired[
        "capo_sagemaker.types.monitoring_alert_actions.MonitoringAlertActions"
    ]
    """<p>A list of alert actions taken in response to an alert going into <code>InAlert</code> status.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MonitoringAlertSummary:
    out: MonitoringAlertSummary = {}  # type: ignore[typeddict-item]
    if data.get("MonitoringAlertName") is not None:
        out["monitoring_alert_name"] = data["MonitoringAlertName"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("AlertStatus") is not None:
        import capo_sagemaker.types.monitoring_alert_status

        out["alert_status"] = (
            capo_sagemaker.types.monitoring_alert_status._deserialize_aws_json_1_1(
                data["AlertStatus"]
            )
        )
    if data.get("DatapointsToAlert") is not None:
        out["datapoints_to_alert"] = data["DatapointsToAlert"]
    if data.get("EvaluationPeriod") is not None:
        out["evaluation_period"] = data["EvaluationPeriod"]
    if data.get("Actions") is not None:
        import capo_sagemaker.types.monitoring_alert_actions

        out["actions"] = (
            capo_sagemaker.types.monitoring_alert_actions._deserialize_aws_json_1_1(
                data["Actions"]
            )
        )
    return out
