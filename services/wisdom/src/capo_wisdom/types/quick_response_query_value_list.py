"""Generated from Smithy shape ``com.amazonaws.wisdom#QuickResponseQueryValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wisdom.types.quick_response_query_value

QuickResponseQueryValueList: TypeAlias = list[
    "capo_wisdom.types.quick_response_query_value.QuickResponseQueryValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: QuickResponseQueryValueList) -> list:
    return list(value)
