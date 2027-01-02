"""Generated from Smithy shape ``com.amazonaws.panorama#ConflictExceptionErrorArgumentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.conflict_exception_error_argument

ConflictExceptionErrorArgumentList: TypeAlias = list[
    "capo_panorama.types.conflict_exception_error_argument.ConflictExceptionErrorArgument"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConflictExceptionErrorArgumentList:
    import capo_panorama.types.conflict_exception_error_argument

    out: ConflictExceptionErrorArgumentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_panorama.types.conflict_exception_error_argument._deserialize_json(
                item
            )
        )
    return out
