"""Generated from Smithy shape ``com.amazonaws.mgn#AssociateSourceServersRequestSourceServerIDs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.source_server_id

AssociateSourceServersRequestSourceServerIDs: TypeAlias = list[
    "capo_mgn.types.source_server_id.SourceServerID"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssociateSourceServersRequestSourceServerIDs) -> list:
    return list(value)
