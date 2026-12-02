"""Generated from Smithy shape ``com.amazonaws.workspaces#DeleteAgenticContextRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_context_id


class DeleteAgenticContextRequest(TypedDict, closed=True):
    agentic_context_id: "capo_workspaces.types.agentic_context_id.AgenticContextId"
    """<p>The identifier of the context.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteAgenticContextRequest) -> dict:
    out: dict = {}
    out["AgenticContextId"] = value["agentic_context_id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteAgenticContextRequest:
    out: DeleteAgenticContextRequest = {}  # type: ignore[typeddict-item]
    if data.get("AgenticContextId") is not None:
        out["agentic_context_id"] = data["AgenticContextId"]
    else:
        out["agentic_context_id"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteAgenticContextRequest) -> dict:
    out: dict = {}
    out["AgenticContextId"] = value["agentic_context_id"]
    return out


def deserialize_cbor(data: dict) -> DeleteAgenticContextRequest:
    out: DeleteAgenticContextRequest = {}  # type: ignore[typeddict-item]
    if data.get("AgenticContextId") is not None:
        out["agentic_context_id"] = data["AgenticContextId"]
    else:
        out["agentic_context_id"] = ""
    return out
