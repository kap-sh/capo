"""Generated from Smithy shape ``com.amazonaws.connect#CreateContactFlowModuleAliasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.resource_id


class CreateContactFlowModuleAliasResponse(TypedDict, closed=True):
    contact_flow_module_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the flow module.</p>"""
    id: NotRequired["capo_connect.types.resource_id.ResourceId"]
    """<p>The identifier of the alias.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateContactFlowModuleAliasResponse:
    out: CreateContactFlowModuleAliasResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContactFlowModuleArn") is not None:
        out["contact_flow_module_arn"] = data["ContactFlowModuleArn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
