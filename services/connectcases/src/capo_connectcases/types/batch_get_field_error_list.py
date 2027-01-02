"""Generated from Smithy shape ``com.amazonaws.connectcases#BatchGetFieldErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.field_error

BatchGetFieldErrorList: TypeAlias = list[
    "capo_connectcases.types.field_error.FieldError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetFieldErrorList:
    import capo_connectcases.types.field_error

    out: BatchGetFieldErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connectcases.types.field_error._deserialize_json(item))
    return out
