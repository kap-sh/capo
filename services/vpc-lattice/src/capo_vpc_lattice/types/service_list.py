"""Generated from Smithy shape ``com.amazonaws.vpclattice#ServiceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_vpc_lattice.types.service_summary

ServiceList: TypeAlias = list["capo_vpc_lattice.types.service_summary.ServiceSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceList:
    import capo_vpc_lattice.types.service_summary

    out: ServiceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_vpc_lattice.types.service_summary._deserialize_json(item))
    return out
