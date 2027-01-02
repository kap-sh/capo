"""Generated from Smithy shape ``com.amazonaws.vpclattice#PortRangeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_vpc_lattice.types.port_range

PortRangeList: TypeAlias = list["capo_vpc_lattice.types.port_range.PortRange"]


# --- restJson1 ser/de ---
def _serialize_json(value: PortRangeList) -> list:
    return list(value)


def _deserialize_json(data: list) -> PortRangeList:
    return [item for item in data if item is not None]
