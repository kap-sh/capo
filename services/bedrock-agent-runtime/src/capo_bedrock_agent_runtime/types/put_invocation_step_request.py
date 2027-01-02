"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#PutInvocationStepRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.date_timestamp
    import capo_bedrock_agent_runtime.types.invocation_identifier
    import capo_bedrock_agent_runtime.types.invocation_step_payload
    import capo_bedrock_agent_runtime.types.session_identifier
    import capo_bedrock_agent_runtime.types.uuid


class PutInvocationStepRequest(TypedDict, closed=True):
    session_identifier: (
        "capo_bedrock_agent_runtime.types.session_identifier.SessionIdentifier"
    )
    """<p>The unique identifier for the session to add the invocation step to. You can specify either the session's <code>sessionId</code> or its Amazon Resource Name (ARN).</p>"""
    invocation_identifier: (
        "capo_bedrock_agent_runtime.types.invocation_identifier.InvocationIdentifier"
    )
    """<p>The unique identifier (in UUID format) of the invocation to add the invocation step to.</p>"""
    invocation_step_time: (
        "capo_bedrock_agent_runtime.types.date_timestamp.DateTimestamp"
    )
    """<p>The timestamp for when the invocation step occurred.</p>"""
    payload: (
        "capo_bedrock_agent_runtime.types.invocation_step_payload.InvocationStepPayload"
    )
    """<p>The payload for the invocation step, including text and images for the interaction.</p>"""
    invocation_step_id: NotRequired["capo_bedrock_agent_runtime.types.uuid.Uuid"]
    """<p>The unique identifier of the invocation step in UUID format.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutInvocationStepRequest) -> dict:
    out: dict = {}
    out["invocationIdentifier"] = value["invocation_identifier"]
    import capo_bedrock_agent_runtime.types.date_timestamp

    out["invocationStepTime"] = (
        capo_bedrock_agent_runtime.types.date_timestamp._serialize_json(
            value["invocation_step_time"]
        )
    )
    import capo_bedrock_agent_runtime.types.invocation_step_payload

    out["payload"] = (
        capo_bedrock_agent_runtime.types.invocation_step_payload._serialize_json(
            value["payload"]
        )
    )
    if "invocation_step_id" in value:
        out["invocationStepId"] = value["invocation_step_id"]
    return out


def _redact_sensitive(value: PutInvocationStepRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "payload" in value:
        import capo_bedrock_agent_runtime.types.invocation_step_payload

        out["payload"] = (
            capo_bedrock_agent_runtime.types.invocation_step_payload._redact_sensitive(
                value["payload"]
            )
        )
    return out
