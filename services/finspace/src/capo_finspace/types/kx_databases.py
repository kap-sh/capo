"""Generated from Smithy shape ``com.amazonaws.finspace#KxDatabases``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace.types.kx_database_list_entry

KxDatabases: TypeAlias = list[
    "capo_finspace.types.kx_database_list_entry.KxDatabaseListEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> KxDatabases:
    import capo_finspace.types.kx_database_list_entry

    out: KxDatabases = []
    for item in data:
        if item is None:
            continue
        out.append(capo_finspace.types.kx_database_list_entry._deserialize_json(item))
    return out
