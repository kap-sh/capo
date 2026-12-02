"""Generated from Smithy shape ``com.amazonaws.workspaces#CreateAgenticContextResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_context_id


class CreateAgenticContextResult(TypedDict, closed=True):
    agentic_context_id: "capo_workspaces.types.agentic_context_id.AgenticContextId"
    """<p>The identifier of the context.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateAgenticContextResult) -> dict:
    out: dict = {}
    out["AgenticContextId"] = value["agentic_context_id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateAgenticContextResult:
    out: CreateAgenticContextResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticContextId") is not None:
        out["agentic_context_id"] = data["AgenticContextId"]
    else:
        out["agentic_context_id"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateAgenticContextResult) -> dict:
    out: dict = {}
    out["AgenticContextId"] = value["agentic_context_id"]
    return out


def deserialize_cbor(data: dict) -> CreateAgenticContextResult:
    out: CreateAgenticContextResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticContextId") is not None:
        out["agentic_context_id"] = data["AgenticContextId"]
    else:
        out["agentic_context_id"] = ""
    return out
