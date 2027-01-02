"""Generated from Smithy shape ``com.amazonaws.vpclattice#ServiceNetworkVpcAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_vpc_lattice.types.service_network_vpc_association_summary

ServiceNetworkVpcAssociationList: TypeAlias = list[
    "capo_vpc_lattice.types.service_network_vpc_association_summary.ServiceNetworkVpcAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceNetworkVpcAssociationList:
    import capo_vpc_lattice.types.service_network_vpc_association_summary

    out: ServiceNetworkVpcAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_vpc_lattice.types.service_network_vpc_association_summary._deserialize_json(
                item
            )
        )
    return out
