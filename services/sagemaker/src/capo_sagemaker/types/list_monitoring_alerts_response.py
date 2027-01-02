"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListMonitoringAlertsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.monitoring_alert_summary_list
    import capo_sagemaker.types.next_token


class ListMonitoringAlertsResponse(TypedDict, closed=True):
    monitoring_alert_summaries: NotRequired[
        "capo_sagemaker.types.monitoring_alert_summary_list.MonitoringAlertSummaryList"
    ]
    """<p>A JSON array where each element is a summary for a monitoring alert.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker returns this token. To retrieve the next set of alerts, use it in the subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListMonitoringAlertsResponse:
    out: ListMonitoringAlertsResponse = {}  # type: ignore[typeddict-item]
    if data.get("MonitoringAlertSummaries") is not None:
        import capo_sagemaker.types.monitoring_alert_summary_list

        out["monitoring_alert_summaries"] = (
            capo_sagemaker.types.monitoring_alert_summary_list._deserialize_aws_json_1_1(
                data["MonitoringAlertSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
