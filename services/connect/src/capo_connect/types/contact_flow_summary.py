"""Generated from Smithy shape ``com.amazonaws.connect#ContactFlowSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.contact_flow_id
    import capo_connect.types.contact_flow_name
    import capo_connect.types.contact_flow_state
    import capo_connect.types.contact_flow_status
    import capo_connect.types.contact_flow_type


class ContactFlowSummary(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.contact_flow_id.ContactFlowId"]
    """<p>The identifier of the flow.</p>"""
    arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the flow.</p>"""
    name: NotRequired["capo_connect.types.contact_flow_name.ContactFlowName"]
    """<p>The name of the flow.</p>"""
    contact_flow_type: NotRequired[
        "capo_connect.types.contact_flow_type.ContactFlowType"
    ]
    """<p>The type of flow.</p>"""
    contact_flow_state: NotRequired[
        "capo_connect.types.contact_flow_state.ContactFlowState"
    ]
    """<p>The type of flow.</p>"""
    contact_flow_status: NotRequired[
        "capo_connect.types.contact_flow_status.ContactFlowStatus"
    ]
    """<p>The status of the flow.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContactFlowSummary:
    out: ContactFlowSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ContactFlowType") is not None:
        import capo_connect.types.contact_flow_type

        out["contact_flow_type"] = (
            capo_connect.types.contact_flow_type._deserialize_json(
                data["ContactFlowType"]
            )
        )
    if data.get("ContactFlowState") is not None:
        import capo_connect.types.contact_flow_state

        out["contact_flow_state"] = (
            capo_connect.types.contact_flow_state._deserialize_json(
                data["ContactFlowState"]
            )
        )
    if data.get("ContactFlowStatus") is not None:
        import capo_connect.types.contact_flow_status

        out["contact_flow_status"] = (
            capo_connect.types.contact_flow_status._deserialize_json(
                data["ContactFlowStatus"]
            )
        )
    return out
