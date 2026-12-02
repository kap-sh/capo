"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelMonitorExecutionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_monitor_execution_count
    import capo_sagemaker.types.model_monitor_execution_reason_code
    import capo_sagemaker.types.model_monitor_execution_status
    import capo_sagemaker.types.timestamp


class ModelMonitorExecutionSummary(TypedDict, closed=True):
    scheduled_at: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the execution was scheduled to run.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.model_monitor_execution_status.ModelMonitorExecutionStatus"
    ]
    """<p>The status of the execution.</p>"""
    started_at: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the execution started.</p>"""
    ended_at: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the execution ended.</p>"""
    traces_sampled: NotRequired[
        "capo_sagemaker.types.model_monitor_execution_count.ModelMonitorExecutionCount"
    ]
    """<p>The number of traces that the execution sampled.</p>"""
    reason_code: NotRequired[
        "capo_sagemaker.types.model_monitor_execution_reason_code.ModelMonitorExecutionReasonCode"
    ]
    """<p>The reason that the execution produced no scored result. This field is absent when the execution produced a scored result.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ModelMonitorExecutionSummary) -> dict:
    out: dict = {}
    if "scheduled_at" in value:
        import capo_sagemaker.types.timestamp

        out["ScheduledAt"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["scheduled_at"]
        )
    if "status" in value:
        import capo_sagemaker.types.model_monitor_execution_status

        out["Status"] = (
            capo_sagemaker.types.model_monitor_execution_status.serialize_aws_json_1_1(
                value["status"]
            )
        )
    if "started_at" in value:
        import capo_sagemaker.types.timestamp

        out["StartedAt"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["started_at"]
        )
    if "ended_at" in value:
        import capo_sagemaker.types.timestamp

        out["EndedAt"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["ended_at"]
        )
    if "traces_sampled" in value:
        out["TracesSampled"] = value["traces_sampled"]
    if "reason_code" in value:
        import capo_sagemaker.types.model_monitor_execution_reason_code

        out["ReasonCode"] = (
            capo_sagemaker.types.model_monitor_execution_reason_code.serialize_aws_json_1_1(
                value["reason_code"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> ModelMonitorExecutionSummary:
    out: ModelMonitorExecutionSummary = {}  # type: ignore[typeddict-item]
    if data.get("ScheduledAt") is not None:
        import capo_sagemaker.types.timestamp

        out["scheduled_at"] = capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
            data["ScheduledAt"]
        )
    if data.get("Status") is not None:
        import capo_sagemaker.types.model_monitor_execution_status

        out["status"] = (
            capo_sagemaker.types.model_monitor_execution_status.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("StartedAt") is not None:
        import capo_sagemaker.types.timestamp

        out["started_at"] = capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
            data["StartedAt"]
        )
    if data.get("EndedAt") is not None:
        import capo_sagemaker.types.timestamp

        out["ended_at"] = capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
            data["EndedAt"]
        )
    if data.get("TracesSampled") is not None:
        out["traces_sampled"] = data["TracesSampled"]
    if data.get("ReasonCode") is not None:
        import capo_sagemaker.types.model_monitor_execution_reason_code

        out["reason_code"] = (
            capo_sagemaker.types.model_monitor_execution_reason_code.deserialize_aws_json_1_1(
                data["ReasonCode"]
            )
        )
    return out
