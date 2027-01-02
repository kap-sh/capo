"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListOfDataSetEntry``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dataexchange.types.data_set_entry

ListOfDataSetEntry: TypeAlias = list[
    "capo_dataexchange.types.data_set_entry.DataSetEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfDataSetEntry:
    import capo_dataexchange.types.data_set_entry

    out: ListOfDataSetEntry = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dataexchange.types.data_set_entry._deserialize_json(item))
    return out
