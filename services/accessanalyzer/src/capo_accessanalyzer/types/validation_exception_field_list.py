"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#ValidationExceptionFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.validation_exception_field

ValidationExceptionFieldList: TypeAlias = list[
    "capo_accessanalyzer.types.validation_exception_field.ValidationExceptionField"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ValidationExceptionFieldList:
    import capo_accessanalyzer.types.validation_exception_field

    out: ValidationExceptionFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_accessanalyzer.types.validation_exception_field.deserialize_json(item)
        )
    return out
