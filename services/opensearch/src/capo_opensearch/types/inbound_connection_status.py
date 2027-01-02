"""Generated from Smithy shape ``com.amazonaws.opensearch#InboundConnectionStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.connection_status_message
    import capo_opensearch.types.inbound_connection_status_code


class InboundConnectionStatus(TypedDict, closed=True):
    status_code: NotRequired[
        "capo_opensearch.types.inbound_connection_status_code.InboundConnectionStatusCode"
    ]
    """<p>The status code for the connection. Can be one of the following:</p> <ul> <li> <p> <b>PENDING_ACCEPTANCE</b> - Inbound connection is not yet accepted by the remote domain owner.</p> </li> <li> <p> <b>APPROVED</b>: Inbound connection is pending acceptance by the remote domain owner.</p> </li> <li> <p> <b>PROVISIONING</b>: Inbound connection is being provisioned.</p> </li> <li> <p> <b>ACTIVE</b>: Inbound connection is active and ready to use.</p> </li> <li> <p> <b>REJECTING</b>: Inbound connection rejection is in process.</p> </li> <li> <p> <b>REJECTED</b>: Inbound connection is rejected.</p> </li> <li> <p> <b>DELETING</b>: Inbound connection deletion is in progress.</p> </li> <li> <p> <b>DELETED</b>: Inbound connection is deleted and can no longer be used.</p> </li> </ul>"""
    message: NotRequired[
        "capo_opensearch.types.connection_status_message.ConnectionStatusMessage"
    ]
    """<p>Information about the connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InboundConnectionStatus:
    out: InboundConnectionStatus = {}  # type: ignore[typeddict-item]
    if data.get("StatusCode") is not None:
        import capo_opensearch.types.inbound_connection_status_code

        out["status_code"] = (
            capo_opensearch.types.inbound_connection_status_code._deserialize_json(
                data["StatusCode"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
