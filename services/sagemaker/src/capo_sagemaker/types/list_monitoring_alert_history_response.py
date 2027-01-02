"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListMonitoringAlertHistoryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.monitoring_alert_history_list
    import capo_sagemaker.types.next_token


class ListMonitoringAlertHistoryResponse(TypedDict, closed=True):
    monitoring_alert_history: NotRequired[
        "capo_sagemaker.types.monitoring_alert_history_list.MonitoringAlertHistoryList"
    ]
    """<p>An alert history for a model monitoring schedule.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker returns this token. To retrieve the next set of alerts, use it in the subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListMonitoringAlertHistoryResponse:
    out: ListMonitoringAlertHistoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("MonitoringAlertHistory") is not None:
        import capo_sagemaker.types.monitoring_alert_history_list

        out["monitoring_alert_history"] = (
            capo_sagemaker.types.monitoring_alert_history_list._deserialize_aws_json_1_1(
                data["MonitoringAlertHistory"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
