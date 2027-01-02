"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfValidationError``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.validation_error

__listOfValidationError: TypeAlias = list[
    "capo_medialive.types.validation_error.ValidationError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfValidationError:
    import capo_medialive.types.validation_error

    out: __listOfValidationError = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.validation_error._deserialize_json(item))
    return out
