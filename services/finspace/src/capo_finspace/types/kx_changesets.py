"""Generated from Smithy shape ``com.amazonaws.finspace#KxChangesets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace.types.kx_changeset_list_entry

KxChangesets: TypeAlias = list[
    "capo_finspace.types.kx_changeset_list_entry.KxChangesetListEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> KxChangesets:
    import capo_finspace.types.kx_changeset_list_entry

    out: KxChangesets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_finspace.types.kx_changeset_list_entry._deserialize_json(item))
    return out
