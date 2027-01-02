"""Generated from Smithy shape ``com.amazonaws.connect#CreateContactFlowModuleVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.resource_version


class CreateContactFlowModuleVersionResponse(TypedDict, closed=True):
    contact_flow_module_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the flow module.</p>"""
    version: NotRequired["capo_connect.types.resource_version.ResourceVersion"]
    """<p>The version of the flow module.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateContactFlowModuleVersionResponse:
    out: CreateContactFlowModuleVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContactFlowModuleArn") is not None:
        out["contact_flow_module_arn"] = data["ContactFlowModuleArn"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    return out
