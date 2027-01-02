"""Generated from Smithy shape ``com.amazonaws.connect#ChatEntryPointParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_flow_id


class ChatEntryPointParameters(TypedDict, closed=True):
    flow_id: NotRequired["capo_connect.types.contact_flow_id.ContactFlowId"]
    """<p>The flow identifier for the test.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ChatEntryPointParameters) -> dict:
    out: dict = {}
    if "flow_id" in value:
        out["FlowId"] = value["flow_id"]
    return out


def _deserialize_json(data: dict) -> ChatEntryPointParameters:
    out: ChatEntryPointParameters = {}  # type: ignore[typeddict-item]
    if data.get("FlowId") is not None:
        out["flow_id"] = data["FlowId"]
    return out
