"""Generated from Smithy shape ``com.amazonaws.mgn#ConnectorIDsFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.connector_id

ConnectorIDsFilter: TypeAlias = list["capo_mgn.types.connector_id.ConnectorID"]


# --- restJson1 ser/de ---
def _serialize_json(value: ConnectorIDsFilter) -> list:
    return list(value)
