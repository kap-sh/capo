"""Generated from Smithy shape ``com.amazonaws.connect#CreateContactFlowVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.resource_version


class CreateContactFlowVersionResponse(TypedDict, closed=True):
    contact_flow_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the flow.</p>"""
    version: NotRequired["capo_connect.types.resource_version.ResourceVersion"]
    """<p>The identifier of the flow version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateContactFlowVersionResponse:
    out: CreateContactFlowVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContactFlowArn") is not None:
        out["contact_flow_arn"] = data["ContactFlowArn"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    return out
