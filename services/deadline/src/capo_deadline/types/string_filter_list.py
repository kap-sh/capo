"""Generated from Smithy shape ``com.amazonaws.deadline#StringFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.string_filter

StringFilterList: TypeAlias = list["capo_deadline.types.string_filter.StringFilter"]


# --- restJson1 ser/de ---
def _serialize_json(value: StringFilterList) -> list:
    return list(value)
