"""Generated from Smithy shape ``com.amazonaws.vpclattice#SubnetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_vpc_lattice.types.subnet_id

SubnetList: TypeAlias = list["capo_vpc_lattice.types.subnet_id.SubnetId"]


# --- restJson1 ser/de ---
def _serialize_json(value: SubnetList) -> list:
    return list(value)


def _deserialize_json(data: list) -> SubnetList:
    return [item for item in data if item is not None]
