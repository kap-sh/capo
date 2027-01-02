"""Generated from Smithy shape ``com.amazonaws.mgn#StartCutoverRequestSourceServerIDs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.source_server_id

StartCutoverRequestSourceServerIDs: TypeAlias = list[
    "capo_mgn.types.source_server_id.SourceServerID"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StartCutoverRequestSourceServerIDs) -> list:
    return list(value)
