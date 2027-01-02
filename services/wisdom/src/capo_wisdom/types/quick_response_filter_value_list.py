"""Generated from Smithy shape ``com.amazonaws.wisdom#QuickResponseFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wisdom.types.quick_response_filter_value

QuickResponseFilterValueList: TypeAlias = list[
    "capo_wisdom.types.quick_response_filter_value.QuickResponseFilterValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: QuickResponseFilterValueList) -> list:
    return list(value)
