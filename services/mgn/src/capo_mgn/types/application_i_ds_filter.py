"""Generated from Smithy shape ``com.amazonaws.mgn#ApplicationIDsFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.application_id

ApplicationIDsFilter: TypeAlias = list["capo_mgn.types.application_id.ApplicationID"]


# --- restJson1 ser/de ---
def _serialize_json(value: ApplicationIDsFilter) -> list:
    return list(value)
