"""Generated from Smithy shape ``com.amazonaws.vpclattice#ServiceNetworkList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_vpc_lattice.types.service_network_summary

ServiceNetworkList: TypeAlias = list[
    "capo_vpc_lattice.types.service_network_summary.ServiceNetworkSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceNetworkList:
    import capo_vpc_lattice.types.service_network_summary

    out: ServiceNetworkList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_vpc_lattice.types.service_network_summary._deserialize_json(item)
        )
    return out
