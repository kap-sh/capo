"""Generated from Smithy shape ``com.amazonaws.appmonetization#FilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.filter_value

FilterValues: TypeAlias = list["capo_appmonetization.types.filter_value.FilterValue"]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterValues) -> list:
    return list(value)
