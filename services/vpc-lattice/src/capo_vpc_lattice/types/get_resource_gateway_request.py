"""Generated from Smithy shape ``com.amazonaws.vpclattice#GetResourceGatewayRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.resource_gateway_identifier


class GetResourceGatewayRequest(TypedDict, closed=True):
    resource_gateway_identifier: (
        "capo_vpc_lattice.types.resource_gateway_identifier.ResourceGatewayIdentifier"
    )
    """<p>The ID of the resource gateway.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetResourceGatewayRequest) -> dict:
    out: dict = {}
    return out
