"""Generated from Smithy shape ``com.amazonaws.braket#ProgramSetValidationFailuresList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_braket.types.program_set_validation_failure

ProgramSetValidationFailuresList: TypeAlias = list[
    "capo_braket.types.program_set_validation_failure.ProgramSetValidationFailure"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProgramSetValidationFailuresList:
    import capo_braket.types.program_set_validation_failure

    out: ProgramSetValidationFailuresList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_braket.types.program_set_validation_failure._deserialize_json(item)
        )
    return out
