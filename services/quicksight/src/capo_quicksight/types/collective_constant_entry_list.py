"""Generated from Smithy shape ``com.amazonaws.quicksight#CollectiveConstantEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.collective_constant_entry

CollectiveConstantEntryList: TypeAlias = list[
    "capo_quicksight.types.collective_constant_entry.CollectiveConstantEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CollectiveConstantEntryList) -> list:
    import capo_quicksight.types.collective_constant_entry

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.collective_constant_entry._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> CollectiveConstantEntryList:
    import capo_quicksight.types.collective_constant_entry

    out: CollectiveConstantEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.collective_constant_entry._deserialize_json(item)
        )
    return out
