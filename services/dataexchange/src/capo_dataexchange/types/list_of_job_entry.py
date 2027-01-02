"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListOfJobEntry``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dataexchange.types.job_entry

ListOfJobEntry: TypeAlias = list["capo_dataexchange.types.job_entry.JobEntry"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfJobEntry:
    import capo_dataexchange.types.job_entry

    out: ListOfJobEntry = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dataexchange.types.job_entry._deserialize_json(item))
    return out
