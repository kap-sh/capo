"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#OrganizationalUnitIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_security_manager.types.organizational_unit_id

OrganizationalUnitIdList: TypeAlias = list[
    "capo_network_security_manager.types.organizational_unit_id.OrganizationalUnitId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OrganizationalUnitIdList) -> list:
    return list(value)
