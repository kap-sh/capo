"""Generated from Smithy shape ``com.amazonaws.workspaces#DeleteAgenticContextRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_context_id


class DeleteAgenticContextRequest(TypedDict, closed=True):
    agentic_context_id: "capo_workspaces.types.agentic_context_id.AgenticContextId"
    """<p>The identifier of the context.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteAgenticContextRequest) -> dict:
    out: dict = {}
    out["AgenticContextId"] = value["agentic_context_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteAgenticContextRequest) -> dict:
    out: dict = {}
    out["AgenticContextId"] = value["agentic_context_id"]
    return out
