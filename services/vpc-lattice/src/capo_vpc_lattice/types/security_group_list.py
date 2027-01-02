"""Generated from Smithy shape ``com.amazonaws.vpclattice#SecurityGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_vpc_lattice.types.security_group_id

SecurityGroupList: TypeAlias = list[
    "capo_vpc_lattice.types.security_group_id.SecurityGroupId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityGroupList) -> list:
    return list(value)


def _deserialize_json(data: list) -> SecurityGroupList:
    return [item for item in data if item is not None]
