"""Generated from Smithy shape ``com.amazonaws.connect#CreateContactFlowModuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.contact_flow_module_id


class CreateContactFlowModuleResponse(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.contact_flow_module_id.ContactFlowModuleId"]
    """<p>The identifier of the flow module.</p>"""
    arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the flow module.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateContactFlowModuleResponse:
    out: CreateContactFlowModuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
