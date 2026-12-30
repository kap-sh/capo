"""Generated from Smithy shape ``com.amazonaws.dsql#ValidationExceptionFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dsql.types.validation_exception_field

ValidationExceptionFieldList: TypeAlias = list[
    "capo_dsql.types.validation_exception_field.ValidationExceptionField"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ValidationExceptionFieldList:
    import capo_dsql.types.validation_exception_field

    out: ValidationExceptionFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dsql.types.validation_exception_field.deserialize_json(item))
    return out
