"""Generated from Smithy shape ``com.amazonaws.vpclattice#ServiceNetworkResourceAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_vpc_lattice.types.service_network_resource_association_summary

ServiceNetworkResourceAssociationList: TypeAlias = list[
    "capo_vpc_lattice.types.service_network_resource_association_summary.ServiceNetworkResourceAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceNetworkResourceAssociationList:
    import capo_vpc_lattice.types.service_network_resource_association_summary

    out: ServiceNetworkResourceAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_vpc_lattice.types.service_network_resource_association_summary._deserialize_json(
                item
            )
        )
    return out
