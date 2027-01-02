"""Generated from Smithy shape ``com.amazonaws.connectcases#FieldOptionErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.field_option_error

FieldOptionErrorList: TypeAlias = list[
    "capo_connectcases.types.field_option_error.FieldOptionError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FieldOptionErrorList:
    import capo_connectcases.types.field_option_error

    out: FieldOptionErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connectcases.types.field_option_error._deserialize_json(item))
    return out
