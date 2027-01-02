"""Generated from Smithy shape ``com.amazonaws.connect#CreateContactFlowResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.contact_flow_id
    import capo_connect.types.flow_content_sha256


class CreateContactFlowResponse(TypedDict, closed=True):
    contact_flow_id: NotRequired["capo_connect.types.contact_flow_id.ContactFlowId"]
    """<p>The identifier of the flow.</p>"""
    contact_flow_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the flow.</p>"""
    flow_content_sha256: NotRequired[
        "capo_connect.types.flow_content_sha256.FlowContentSha256"
    ]
    """<p>Indicates the checksum value of the latest published flow content.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateContactFlowResponse:
    out: CreateContactFlowResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContactFlowId") is not None:
        out["contact_flow_id"] = data["ContactFlowId"]
    if data.get("ContactFlowArn") is not None:
        out["contact_flow_arn"] = data["ContactFlowArn"]
    if data.get("FlowContentSha256") is not None:
        out["flow_content_sha256"] = data["FlowContentSha256"]
    return out
