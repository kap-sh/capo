"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#OrganizationUnitIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.organization_unit_identifier

OrganizationUnitIdentifiers: TypeAlias = list[
    "capo_observabilityadmin.types.organization_unit_identifier.OrganizationUnitIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OrganizationUnitIdentifiers) -> list:
    return list(value)
