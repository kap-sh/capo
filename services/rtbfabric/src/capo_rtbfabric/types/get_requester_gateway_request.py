"""Generated from Smithy shape ``com.amazonaws.rtbfabric#GetRequesterGatewayRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.gateway_id


class GetRequesterGatewayRequest(TypedDict, closed=True):
    gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId"
    """<p>The unique identifier of the gateway.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetRequesterGatewayRequest) -> dict:
    out: dict = {}
    return out
