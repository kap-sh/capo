"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#GetInvocationStepResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.invocation_step


class GetInvocationStepResponse(TypedDict, closed=True):
    invocation_step: "capo_bedrock_agent_runtime.types.invocation_step.InvocationStep"
    """<p>The complete details of the requested invocation step.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetInvocationStepResponse:
    out: GetInvocationStepResponse = {}  # type: ignore[typeddict-item]
    if data.get("invocationStep") is not None:
        import capo_bedrock_agent_runtime.types.invocation_step

        out["invocation_step"] = (
            capo_bedrock_agent_runtime.types.invocation_step._deserialize_json(
                data["invocationStep"]
            )
        )
    else:
        raise DeserializationError("GetInvocationStepResponse.invocation_step required")
    return out


def _redact_sensitive(value: GetInvocationStepResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "invocation_step" in value:
        import capo_bedrock_agent_runtime.types.invocation_step

        out["invocation_step"] = (
            capo_bedrock_agent_runtime.types.invocation_step._redact_sensitive(
                value["invocation_step"]
            )
        )
    return out
