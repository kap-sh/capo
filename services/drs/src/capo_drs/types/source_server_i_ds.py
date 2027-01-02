"""Generated from Smithy shape ``com.amazonaws.drs#SourceServerIDs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.source_server_id

SourceServerIDs: TypeAlias = list["capo_drs.types.source_server_id.SourceServerID"]


# --- restJson1 ser/de ---
def _serialize_json(value: SourceServerIDs) -> list:
    return list(value)
