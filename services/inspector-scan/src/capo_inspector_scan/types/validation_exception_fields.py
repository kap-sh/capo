"""Generated from Smithy shape ``com.amazonaws.inspectorscan#ValidationExceptionFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector_scan.types.validation_exception_field

ValidationExceptionFields: TypeAlias = list[
    "capo_inspector_scan.types.validation_exception_field.ValidationExceptionField"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ValidationExceptionFields:
    import capo_inspector_scan.types.validation_exception_field

    out: ValidationExceptionFields = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_inspector_scan.types.validation_exception_field._deserialize_json(item)
        )
    return out
