"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfRandomSplitEntry``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.random_split_entry

ListOfRandomSplitEntry: TypeAlias = list[
    "capo_pinpoint.types.random_split_entry.RandomSplitEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfRandomSplitEntry) -> list:
    import capo_pinpoint.types.random_split_entry

    out: list = []
    for item in value:
        out.append(capo_pinpoint.types.random_split_entry._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ListOfRandomSplitEntry:
    import capo_pinpoint.types.random_split_entry

    out: ListOfRandomSplitEntry = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint.types.random_split_entry._deserialize_json(item))
    return out
