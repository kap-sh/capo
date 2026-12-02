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
def serialize_aws_json_1_1(value: GetAgenticContextResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_context

    out["AgenticContext"] = (
        capo_workspaces.types.agentic_context.serialize_aws_json_1_1(
            value["agentic_context"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> GetAgenticContextResult:
    out: GetAgenticContextResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticContext") is not None:
        import capo_workspaces.types.agentic_context

        out["agentic_context"] = (
            capo_workspaces.types.agentic_context.deserialize_aws_json_1_1(
                data["AgenticContext"]
            )
        )
    else:
        raise DeserializationError("GetAgenticContextResult.agentic_context required")
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetAgenticContextResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_context

    out["AgenticContext"] = capo_workspaces.types.agentic_context.serialize_cbor(
        value["agentic_context"]
    )
    return out


def deserialize_cbor(data: dict) -> GetAgenticContextResult:
    out: GetAgenticContextResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticContext") is not None:
        import capo_workspaces.types.agentic_context

        out["agentic_context"] = capo_workspaces.types.agentic_context.deserialize_cbor(
            data["AgenticContext"]
        )
    else:
        raise DeserializationError("GetAgenticContextResult.agentic_context required")
    return out


def redact_sensitive(value: GetAgenticContextResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "agentic_context" in value:
        import capo_workspaces.types.agentic_context

        out["agentic_context"] = capo_workspaces.types.agentic_context.redact_sensitive(
            value["agentic_context"]
        )
    return out
