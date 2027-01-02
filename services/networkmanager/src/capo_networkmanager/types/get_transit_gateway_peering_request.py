"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetTransitGatewayPeeringRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.peering_id


class GetTransitGatewayPeeringRequest(TypedDict, closed=True):
    peering_id: "capo_networkmanager.types.peering_id.PeeringId"
    """<p>The ID of the peering request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetTransitGatewayPeeringRequest) -> dict:
    out: dict = {}
    return out
