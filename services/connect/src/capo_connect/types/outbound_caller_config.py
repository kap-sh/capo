"""Generated from Smithy shape ``com.amazonaws.connect#OutboundCallerConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_flow_id
    import capo_connect.types.outbound_caller_id_name
    import capo_connect.types.phone_number_id


class OutboundCallerConfig(TypedDict, closed=True):
    outbound_caller_id_name: NotRequired[
        "capo_connect.types.outbound_caller_id_name.OutboundCallerIdName"
    ]
    """<p>The caller ID name.</p>"""
    outbound_caller_id_number_id: NotRequired[
        "capo_connect.types.phone_number_id.PhoneNumberId"
    ]
    """<p>The caller ID number.</p>"""
    outbound_flow_id: NotRequired["capo_connect.types.contact_flow_id.ContactFlowId"]
    """<p>The outbound whisper flow to be used during an outbound call.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OutboundCallerConfig) -> dict:
    out: dict = {}
    if "outbound_caller_id_name" in value:
        out["OutboundCallerIdName"] = value["outbound_caller_id_name"]
    if "outbound_caller_id_number_id" in value:
        out["OutboundCallerIdNumberId"] = value["outbound_caller_id_number_id"]
    if "outbound_flow_id" in value:
        out["OutboundFlowId"] = value["outbound_flow_id"]
    return out


def _deserialize_json(data: dict) -> OutboundCallerConfig:
    out: OutboundCallerConfig = {}  # type: ignore[typeddict-item]
    if data.get("OutboundCallerIdName") is not None:
        out["outbound_caller_id_name"] = data["OutboundCallerIdName"]
    if data.get("OutboundCallerIdNumberId") is not None:
        out["outbound_caller_id_number_id"] = data["OutboundCallerIdNumberId"]
    if data.get("OutboundFlowId") is not None:
        out["outbound_flow_id"] = data["OutboundFlowId"]
    return out
