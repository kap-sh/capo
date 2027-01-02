"""Generated from Smithy shape ``com.amazonaws.s3vectors#ValidationExceptionFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3vectors.types.validation_exception_field

ValidationExceptionFieldList: TypeAlias = list[
    "capo_s3vectors.types.validation_exception_field.ValidationExceptionField"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ValidationExceptionFieldList:
    import capo_s3vectors.types.validation_exception_field

    out: ValidationExceptionFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_s3vectors.types.validation_exception_field._deserialize_json(item)
        )
    return out
