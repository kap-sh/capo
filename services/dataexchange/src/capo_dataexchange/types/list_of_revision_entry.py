"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListOfRevisionEntry``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dataexchange.types.revision_entry

ListOfRevisionEntry: TypeAlias = list[
    "capo_dataexchange.types.revision_entry.RevisionEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfRevisionEntry:
    import capo_dataexchange.types.revision_entry

    out: ListOfRevisionEntry = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dataexchange.types.revision_entry._deserialize_json(item))
    return out
