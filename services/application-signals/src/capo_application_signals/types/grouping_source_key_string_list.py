"""Generated from Smithy shape ``com.amazonaws.applicationsignals#GroupingSourceKeyStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.grouping_string

GroupingSourceKeyStringList: TypeAlias = list[
    "capo_application_signals.types.grouping_string.GroupingString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GroupingSourceKeyStringList) -> list:
    return list(value)


def _deserialize_json(data: list) -> GroupingSourceKeyStringList:
    return [item for item in data if item is not None]
