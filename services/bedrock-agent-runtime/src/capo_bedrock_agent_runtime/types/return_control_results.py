"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ReturnControlResults``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.return_control_invocation_results


class ReturnControlResults(TypedDict, closed=True):
    invocation_id: NotRequired["str"]
    """<p>The action's invocation ID.</p>"""
    return_control_invocation_results: NotRequired[
        "capo_bedrock_agent_runtime.types.return_control_invocation_results.ReturnControlInvocationResults"
    ]
    """<p>The action invocation result.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReturnControlResults:
    out: ReturnControlResults = {}  # type: ignore[typeddict-item]
    if data.get("invocationId") is not None:
        out["invocation_id"] = data["invocationId"]
    if data.get("returnControlInvocationResults") is not None:
        import capo_bedrock_agent_runtime.types.return_control_invocation_results

        out["return_control_invocation_results"] = (
            capo_bedrock_agent_runtime.types.return_control_invocation_results._deserialize_json(
                data["returnControlInvocationResults"]
            )
        )
    return out


def _redact_sensitive(value: ReturnControlResults) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "return_control_invocation_results" in value:
        import capo_bedrock_agent_runtime.types.return_control_invocation_results

        out["return_control_invocation_results"] = (
            capo_bedrock_agent_runtime.types.return_control_invocation_results._redact_sensitive(
                value["return_control_invocation_results"]
            )
        )
    return out
