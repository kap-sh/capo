"""Generated from Smithy shape ``com.amazonaws.forecast#DescribeMonitorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.arn
    import capo_forecast.types.baseline
    import capo_forecast.types.evaluation_state
    import capo_forecast.types.long
    import capo_forecast.types.message
    import capo_forecast.types.name
    import capo_forecast.types.status
    import capo_forecast.types.timestamp


class DescribeMonitorResponse(TypedDict, closed=True):
    monitor_name: NotRequired["capo_forecast.types.name.Name"]
    """<p>The name of the monitor.</p>"""
    monitor_arn: NotRequired["capo_forecast.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the monitor resource described.</p>"""
    resource_arn: NotRequired["capo_forecast.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the auto predictor being monitored.</p>"""
    status: NotRequired["capo_forecast.types.status.Status"]
    """<p>The status of the monitor resource.</p>"""
    last_evaluation_time: NotRequired["capo_forecast.types.timestamp.Timestamp"]
    """<p>The timestamp of the latest evaluation completed by the monitor.</p>"""
    last_evaluation_state: NotRequired[
        "capo_forecast.types.evaluation_state.EvaluationState"
    ]
    """<p>The state of the monitor's latest evaluation.</p>"""
    baseline: NotRequired["capo_forecast.types.baseline.Baseline"]
    """<p>Metrics you can use as a baseline for comparison purposes. Use these values you interpret monitoring results for an auto predictor.</p>"""
    message: NotRequired["capo_forecast.types.message.Message"]
    """<p>An error message, if any, for the monitor.</p>"""
    creation_time: NotRequired["capo_forecast.types.timestamp.Timestamp"]
    """<p>The timestamp for when the monitor resource was created.</p>"""
    last_modification_time: NotRequired["capo_forecast.types.timestamp.Timestamp"]
    """<p>The timestamp of the latest modification to the monitor.</p>"""
    estimated_evaluation_time_remaining_in_minutes: NotRequired[
        "capo_forecast.types.long.Long"
    ]
    """<p>The estimated number of minutes remaining before the monitor resource finishes its current evaluation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeMonitorResponse:
    out: DescribeMonitorResponse = {}  # type: ignore[typeddict-item]
    if data.get("MonitorName") is not None:
        out["monitor_name"] = data["MonitorName"]
    if data.get("MonitorArn") is not None:
        out["monitor_arn"] = data["MonitorArn"]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("LastEvaluationTime") is not None:
        import capo_forecast.types.timestamp

        out["last_evaluation_time"] = (
            capo_forecast.types.timestamp._deserialize_aws_json_1_1(
                data["LastEvaluationTime"]
            )
        )
    if data.get("LastEvaluationState") is not None:
        out["last_evaluation_state"] = data["LastEvaluationState"]
    if data.get("Baseline") is not None:
        import capo_forecast.types.baseline

        out["baseline"] = capo_forecast.types.baseline._deserialize_aws_json_1_1(
            data["Baseline"]
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("CreationTime") is not None:
        import capo_forecast.types.timestamp

        out["creation_time"] = capo_forecast.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastModificationTime") is not None:
        import capo_forecast.types.timestamp

        out["last_modification_time"] = (
            capo_forecast.types.timestamp._deserialize_aws_json_1_1(
                data["LastModificationTime"]
            )
        )
    if data.get("EstimatedEvaluationTimeRemainingInMinutes") is not None:
        out["estimated_evaluation_time_remaining_in_minutes"] = data[
            "EstimatedEvaluationTimeRemainingInMinutes"
        ]
    return out
