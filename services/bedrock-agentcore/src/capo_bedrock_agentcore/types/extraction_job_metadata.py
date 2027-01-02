"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ExtractionJobMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.extraction_job_messages
    import capo_bedrock_agentcore.types.extraction_job_status


class ExtractionJobMetadata(TypedDict, closed=True):
    job_id: "str"
    """<p>The unique identifier for the extraction job.</p>"""
    messages: (
        "capo_bedrock_agentcore.types.extraction_job_messages.ExtractionJobMessages"
    )
    """<p>The messages associated with the extraction job.</p>"""
    status: NotRequired[
        "capo_bedrock_agentcore.types.extraction_job_status.ExtractionJobStatus"
    ]
    """<p>The current status of the extraction job.</p>"""
    failure_reason: NotRequired["str"]
    """<p>The cause of failure, if the job did not complete successfully.</p>"""
    strategy_id: NotRequired["str"]
    """<p>The identifier of the memory strategy for this extraction job.</p>"""
    session_id: NotRequired["str"]
    """<p>The identifier of the session for this extraction job.</p>"""
    actor_id: NotRequired["str"]
    """<p>The identifier of the actor for this extraction job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExtractionJobMetadata:
    out: ExtractionJobMetadata = {}  # type: ignore[typeddict-item]
    if data.get("jobID") is not None:
        out["job_id"] = data["jobID"]
    else:
        out["job_id"] = ""
    if data.get("messages") is not None:
        import capo_bedrock_agentcore.types.extraction_job_messages

        out["messages"] = (
            capo_bedrock_agentcore.types.extraction_job_messages._deserialize_json(
                data["messages"]
            )
        )
    else:
        out["messages"] = {"$unknown": {"name": ""}}
    if data.get("status") is not None:
        import capo_bedrock_agentcore.types.extraction_job_status

        out["status"] = (
            capo_bedrock_agentcore.types.extraction_job_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("failureReason") is not None:
        out["failure_reason"] = data["failureReason"]
    if data.get("strategyId") is not None:
        out["strategy_id"] = data["strategyId"]
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    if data.get("actorId") is not None:
        out["actor_id"] = data["actorId"]
    return out
