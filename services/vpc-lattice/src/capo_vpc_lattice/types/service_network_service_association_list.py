"""Generated from Smithy shape ``com.amazonaws.vpclattice#ServiceNetworkServiceAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_vpc_lattice.types.service_network_service_association_summary

ServiceNetworkServiceAssociationList: TypeAlias = list[
    "capo_vpc_lattice.types.service_network_service_association_summary.ServiceNetworkServiceAssociationSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ServiceNetworkServiceAssociationList:
    import capo_vpc_lattice.types.service_network_service_association_summary

    out: ServiceNetworkServiceAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_vpc_lattice.types.service_network_service_association_summary.deserialize_json(
                item
            )
        )
    return out
