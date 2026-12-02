"""Generated from Smithy shape ``com.amazonaws.quicksight#DeleteInboundConnectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.status_code2


class DeleteInboundConnectorResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code2.StatusCode2"
    """<p>The HTTP status of the request.</p>"""
    request_id: "str"
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    inbound_connector_id: "str"
    """<p>The ID of the deleted inbound connector.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteInboundConnectorResponse) -> dict:
    out: dict = {}
    out["RequestId"] = value["request_id"]
    out["InboundConnectorId"] = value["inbound_connector_id"]
    return out


def deserialize_json(data: dict) -> DeleteInboundConnectorResponse:
    out: DeleteInboundConnectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    else:
        out["request_id"] = ""
    if data.get("InboundConnectorId") is not None:
        out["inbound_connector_id"] = data["InboundConnectorId"]
    else:
        out["inbound_connector_id"] = ""
    return out
