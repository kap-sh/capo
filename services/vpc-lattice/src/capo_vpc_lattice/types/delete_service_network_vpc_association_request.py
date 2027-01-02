"""Generated from Smithy shape ``com.amazonaws.vpclattice#DeleteServiceNetworkVpcAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.service_network_vpc_association_identifier


class DeleteServiceNetworkVpcAssociationRequest(TypedDict, closed=True):
    service_network_vpc_association_identifier: "capo_vpc_lattice.types.service_network_vpc_association_identifier.ServiceNetworkVpcAssociationIdentifier"
    """<p>The ID or ARN of the association.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteServiceNetworkVpcAssociationRequest) -> dict:
    out: dict = {}
    return out
