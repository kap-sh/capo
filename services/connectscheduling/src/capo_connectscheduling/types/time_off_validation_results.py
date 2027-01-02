"""Generated from Smithy shape ``com.amazonaws.connectscheduling#TimeOffValidationResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectscheduling.types.time_off_validation_result

TimeOffValidationResults: TypeAlias = list[
    "capo_connectscheduling.types.time_off_validation_result.TimeOffValidationResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TimeOffValidationResults:
    import capo_connectscheduling.types.time_off_validation_result

    out: TimeOffValidationResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connectscheduling.types.time_off_validation_result._deserialize_json(
                item
            )
        )
    return out
