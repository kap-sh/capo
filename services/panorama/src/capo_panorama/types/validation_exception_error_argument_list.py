"""Generated from Smithy shape ``com.amazonaws.panorama#ValidationExceptionErrorArgumentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.validation_exception_error_argument

ValidationExceptionErrorArgumentList: TypeAlias = list[
    "capo_panorama.types.validation_exception_error_argument.ValidationExceptionErrorArgument"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ValidationExceptionErrorArgumentList:
    import capo_panorama.types.validation_exception_error_argument

    out: ValidationExceptionErrorArgumentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_panorama.types.validation_exception_error_argument._deserialize_json(
                item
            )
        )
    return out
