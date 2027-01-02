"""Generated from Smithy shape ``com.amazonaws.datazone#DomainUnitIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.domain_unit_id

DomainUnitIds: TypeAlias = list["capo_datazone.types.domain_unit_id.DomainUnitId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DomainUnitIds:
    return [item for item in data if item is not None]
