"""Generated from Smithy shape ``com.amazonaws.connect#ResumeContactRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_flow_id
    import capo_connect.types.contact_id
    import capo_connect.types.instance_id


class ResumeContactRequest(TypedDict, closed=True):
    contact_id: "capo_connect.types.contact_id.ContactId"
    """<p>The identifier of the contact.</p>"""
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can find the <code>instanceId</code> in the ARN of the instance.</p>"""
    contact_flow_id: NotRequired["capo_connect.types.contact_flow_id.ContactFlowId"]
    """<p>The identifier of the flow.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResumeContactRequest) -> dict:
    out: dict = {}
    out["ContactId"] = value["contact_id"]
    out["InstanceId"] = value["instance_id"]
    if "contact_flow_id" in value:
        out["ContactFlowId"] = value["contact_flow_id"]
    return out
