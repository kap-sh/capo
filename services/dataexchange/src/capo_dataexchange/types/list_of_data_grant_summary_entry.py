"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListOfDataGrantSummaryEntry``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dataexchange.types.data_grant_summary_entry

ListOfDataGrantSummaryEntry: TypeAlias = list[
    "capo_dataexchange.types.data_grant_summary_entry.DataGrantSummaryEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfDataGrantSummaryEntry:
    import capo_dataexchange.types.data_grant_summary_entry

    out: ListOfDataGrantSummaryEntry = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_dataexchange.types.data_grant_summary_entry._deserialize_json(item)
        )
    return out
