"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#BatchEvaluationProgress``."""

from typing_extensions import NotRequired, TypedDict


class BatchEvaluationProgress(TypedDict, closed=True):
    batch_evaluation_arn: NotRequired["str"]
    """The ARN of the AgentCore batch evaluation that runs the hosted run. Absent until AgentCore accepts the start of the hosted run."""
    total_sessions: NotRequired["int"]
    """The total number of sessions in the batch evaluation."""
    sessions_completed: NotRequired["int"]
    """The number of sessions that have completed."""
    sessions_in_progress: NotRequired["int"]
    """The number of sessions in progress."""
    sessions_failed: NotRequired["int"]
    """The number of sessions that failed."""
    sessions_ignored: NotRequired["int"]
    """The number of sessions the batch evaluation ignored."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchEvaluationProgress) -> dict:
    out: dict = {}
    if "batch_evaluation_arn" in value:
        out["batchEvaluationArn"] = value["batch_evaluation_arn"]
    if "total_sessions" in value:
        out["totalSessions"] = value["total_sessions"]
    if "sessions_completed" in value:
        out["sessionsCompleted"] = value["sessions_completed"]
    if "sessions_in_progress" in value:
        out["sessionsInProgress"] = value["sessions_in_progress"]
    if "sessions_failed" in value:
        out["sessionsFailed"] = value["sessions_failed"]
    if "sessions_ignored" in value:
        out["sessionsIgnored"] = value["sessions_ignored"]
    return out


def deserialize_cbor(data: dict) -> BatchEvaluationProgress:
    out: BatchEvaluationProgress = {}  # type: ignore[typeddict-item]
    if data.get("batchEvaluationArn") is not None:
        out["batch_evaluation_arn"] = data["batchEvaluationArn"]
    if data.get("totalSessions") is not None:
        out["total_sessions"] = data["totalSessions"]
    if data.get("sessionsCompleted") is not None:
        out["sessions_completed"] = data["sessionsCompleted"]
    if data.get("sessionsInProgress") is not None:
        out["sessions_in_progress"] = data["sessionsInProgress"]
    if data.get("sessionsFailed") is not None:
        out["sessions_failed"] = data["sessionsFailed"]
    if data.get("sessionsIgnored") is not None:
        out["sessions_ignored"] = data["sessionsIgnored"]
    return out
