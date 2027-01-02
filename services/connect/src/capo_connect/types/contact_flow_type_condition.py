"""Generated from Smithy shape ``com.amazonaws.connect#ContactFlowTypeCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_flow_type


class ContactFlowTypeCondition(TypedDict, closed=True):
    contact_flow_type: NotRequired[
        "capo_connect.types.contact_flow_type.ContactFlowType"
    ]
    """<p> Contact flow type of the contact flow type condition.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ContactFlowTypeCondition) -> dict:
    out: dict = {}
    if "contact_flow_type" in value:
        import capo_connect.types.contact_flow_type

        out["ContactFlowType"] = capo_connect.types.contact_flow_type._serialize_json(
            value["contact_flow_type"]
        )
    return out
