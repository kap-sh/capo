"""Generated from Smithy shape ``com.amazonaws.workspaces#GetAgenticContextResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_workspaces.errors import DeserializationError

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_context


class GetAgenticContextResult(TypedDict, closed=True):
    agentic_context: "capo_workspaces.types.agentic_context.AgenticContext"
    """<p>The agentic context.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetAgenticContextResult:
    out: GetAgenticContextResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticContext") is not None:
        import capo_workspaces.types.agentic_context

        out["agentic_context"] = (
            capo_workspaces.types.agentic_context._deserialize_aws_json_1_1(
                data["AgenticContext"]
            )
        )
    else:
        raise DeserializationError("GetAgenticContextResult.agentic_context required")
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetAgenticContextResult:
    out: GetAgenticContextResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticContext") is not None:
        import capo_workspaces.types.agentic_context

        out["agentic_context"] = (
            capo_workspaces.types.agentic_context._deserialize_cbor(
                data["AgenticContext"]
            )
        )
    else:
        raise DeserializationError("GetAgenticContextResult.agentic_context required")
    return out


def _redact_sensitive(value: GetAgenticContextResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "agentic_context" in value:
        import capo_workspaces.types.agentic_context

        out["agentic_context"] = (
            capo_workspaces.types.agentic_context._redact_sensitive(
                value["agentic_context"]
            )
        )
    return out
