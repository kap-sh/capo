"""Generated from Smithy shape ``com.amazonaws.outposts#StartConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.connection_id
    import capo_outposts.types.underlay_ip_address


class StartConnectionResponse(TypedDict, closed=True):
    connection_id: NotRequired["capo_outposts.types.connection_id.ConnectionId"]
    """<p> The ID of the connection. </p>"""
    underlay_ip_address: NotRequired[
        "capo_outposts.types.underlay_ip_address.UnderlayIpAddress"
    ]
    """<p> The underlay IP address. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartConnectionResponse:
    out: StartConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionId") is not None:
        out["connection_id"] = data["ConnectionId"]
    if data.get("UnderlayIpAddress") is not None:
        out["underlay_ip_address"] = data["UnderlayIpAddress"]
    return out
