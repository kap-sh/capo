"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListModelMonitorExecutionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.model_monitor_config_name_or_arn
    import capo_sagemaker.types.model_monitor_execution_status
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.timestamp


class ListModelMonitorExecutionsRequest(TypedDict, closed=True):
    model_monitor_config_name_or_arn: NotRequired[
        "capo_sagemaker.types.model_monitor_config_name_or_arn.ModelMonitorConfigNameOrArn"
    ]
    """<p>The name or Amazon Resource Name (ARN) of the model monitor configuration. Specify one of the following:</p> <ul> <li> <p>The name of the model monitor configuration.</p> </li> <li> <p>The Amazon Resource Name (ARN) of the model monitor configuration.</p> </li> </ul>"""
    status_equals: NotRequired[
        "capo_sagemaker.types.model_monitor_execution_status.ModelMonitorExecutionStatus"
    ]
    """<p>A filter that returns only executions with the specified status.</p>"""
    scheduled_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter that returns only executions that were scheduled to run after the specified time.</p>"""
    scheduled_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter that returns only executions that were scheduled to run before the specified time.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous response was truncated, you receive this token. To get the next set of results, use it in your next request.</p>"""
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in the response.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListModelMonitorExecutionsRequest) -> dict:
    out: dict = {}
    if "model_monitor_config_name_or_arn" in value:
        out["ModelMonitorConfigNameOrArn"] = value["model_monitor_config_name_or_arn"]
    if "status_equals" in value:
        import capo_sagemaker.types.model_monitor_execution_status

        out["StatusEquals"] = (
            capo_sagemaker.types.model_monitor_execution_status.serialize_aws_json_1_1(
                value["status_equals"]
            )
        )
    if "scheduled_after" in value:
        import capo_sagemaker.types.timestamp

        out["ScheduledAfter"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["scheduled_after"]
        )
    if "scheduled_before" in value:
        import capo_sagemaker.types.timestamp

        out["ScheduledBefore"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["scheduled_before"]
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListModelMonitorExecutionsRequest:
    out: ListModelMonitorExecutionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("ModelMonitorConfigNameOrArn") is not None:
        out["model_monitor_config_name_or_arn"] = data["ModelMonitorConfigNameOrArn"]
    if data.get("StatusEquals") is not None:
        import capo_sagemaker.types.model_monitor_execution_status

        out["status_equals"] = (
            capo_sagemaker.types.model_monitor_execution_status.deserialize_aws_json_1_1(
                data["StatusEquals"]
            )
        )
    if data.get("ScheduledAfter") is not None:
        import capo_sagemaker.types.timestamp

        out["scheduled_after"] = (
            capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
                data["ScheduledAfter"]
            )
        )
    if data.get("ScheduledBefore") is not None:
        import capo_sagemaker.types.timestamp

        out["scheduled_before"] = (
            capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
                data["ScheduledBefore"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    return out
