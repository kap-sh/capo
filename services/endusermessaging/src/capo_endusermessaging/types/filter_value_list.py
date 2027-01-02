"""Generated from Smithy shape ``com.amazonaws.endusermessaging#FilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_endusermessaging.types.filter_value

FilterValueList: TypeAlias = list[
    "capo_endusermessaging.types.filter_value.FilterValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterValueList) -> list:
    return list(value)
