"""Generated from Smithy shape ``com.amazonaws.vpclattice#ServiceNetworkVpcEndpointAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_vpc_lattice.types.service_network_endpoint_association

ServiceNetworkVpcEndpointAssociationList: TypeAlias = list[
    "capo_vpc_lattice.types.service_network_endpoint_association.ServiceNetworkEndpointAssociation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceNetworkVpcEndpointAssociationList:
    import capo_vpc_lattice.types.service_network_endpoint_association

    out: ServiceNetworkVpcEndpointAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_vpc_lattice.types.service_network_endpoint_association._deserialize_json(
                item
            )
        )
    return out
