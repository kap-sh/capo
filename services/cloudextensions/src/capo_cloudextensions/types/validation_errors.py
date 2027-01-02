"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ValidationErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudextensions.types.validation_error

ValidationErrors: TypeAlias = list[
    "capo_cloudextensions.types.validation_error.ValidationError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ValidationErrors:
    import capo_cloudextensions.types.validation_error

    out: ValidationErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudextensions.types.validation_error._deserialize_json(item))
    return out
