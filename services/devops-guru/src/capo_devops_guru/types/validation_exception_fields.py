"""Generated from Smithy shape ``com.amazonaws.devopsguru#ValidationExceptionFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.validation_exception_field

ValidationExceptionFields: TypeAlias = list[
    "capo_devops_guru.types.validation_exception_field.ValidationExceptionField"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ValidationExceptionFields:
    import capo_devops_guru.types.validation_exception_field

    out: ValidationExceptionFields = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_guru.types.validation_exception_field._deserialize_json(item)
        )
    return out
