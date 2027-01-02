"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListOfEventActionEntry``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dataexchange.types.event_action_entry

ListOfEventActionEntry: TypeAlias = list[
    "capo_dataexchange.types.event_action_entry.EventActionEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfEventActionEntry:
    import capo_dataexchange.types.event_action_entry

    out: ListOfEventActionEntry = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dataexchange.types.event_action_entry._deserialize_json(item))
    return out
