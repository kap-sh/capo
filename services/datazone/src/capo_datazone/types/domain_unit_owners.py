"""Generated from Smithy shape ``com.amazonaws.datazone#DomainUnitOwners``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.domain_unit_owner_properties

DomainUnitOwners: TypeAlias = list[
    "capo_datazone.types.domain_unit_owner_properties.DomainUnitOwnerProperties"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DomainUnitOwners:
    import capo_datazone.types.domain_unit_owner_properties

    out: DomainUnitOwners = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_datazone.types.domain_unit_owner_properties._deserialize_json(item)
        )
    return out
