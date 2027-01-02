"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#InvocationStep``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.date_timestamp
    import capo_bedrock_agent_runtime.types.invocation_step_payload
    import capo_bedrock_agent_runtime.types.uuid


class InvocationStep(TypedDict, closed=True):
    session_id: "capo_bedrock_agent_runtime.types.uuid.Uuid"
    """<p>The unique identifier of the session containing the invocation step.</p>"""
    invocation_id: "capo_bedrock_agent_runtime.types.uuid.Uuid"
    """<p>The unique identifier (in UUID format) for the invocation that includes the invocation step.</p>"""
    invocation_step_id: "capo_bedrock_agent_runtime.types.uuid.Uuid"
    """<p>The unique identifier (in UUID format) for the invocation step.</p>"""
    invocation_step_time: (
        "capo_bedrock_agent_runtime.types.date_timestamp.DateTimestamp"
    )
    """<p>The timestamp for when the invocation step was created.</p>"""
    payload: (
        "capo_bedrock_agent_runtime.types.invocation_step_payload.InvocationStepPayload"
    )
    """<p>Payload content, such as text and images, for the invocation step.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvocationStep:
    out: InvocationStep = {}  # type: ignore[typeddict-item]
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    else:
        out["session_id"] = ""
    if data.get("invocationId") is not None:
        out["invocation_id"] = data["invocationId"]
    else:
        out["invocation_id"] = ""
    if data.get("invocationStepId") is not None:
        out["invocation_step_id"] = data["invocationStepId"]
    else:
        out["invocation_step_id"] = ""
    if data.get("invocationStepTime") is not None:
        import capo_bedrock_agent_runtime.types.date_timestamp

        out["invocation_step_time"] = (
            capo_bedrock_agent_runtime.types.date_timestamp._deserialize_json(
                data["invocationStepTime"]
            )
        )
    else:
        import datetime

        out["invocation_step_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("payload") is not None:
        import capo_bedrock_agent_runtime.types.invocation_step_payload

        out["payload"] = (
            capo_bedrock_agent_runtime.types.invocation_step_payload._deserialize_json(
                data["payload"]
            )
        )
    else:
        out["payload"] = {"$unknown": {"name": ""}}
    return out


def _redact_sensitive(value: InvocationStep) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "payload" in value:
        import capo_bedrock_agent_runtime.types.invocation_step_payload

        out["payload"] = (
            capo_bedrock_agent_runtime.types.invocation_step_payload._redact_sensitive(
                value["payload"]
            )
        )
    return out
