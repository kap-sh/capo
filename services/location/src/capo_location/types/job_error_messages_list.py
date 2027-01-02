"""Generated from Smithy shape ``com.amazonaws.location#JobErrorMessagesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.job_error_message

JobErrorMessagesList: TypeAlias = list[
    "capo_location.types.job_error_message.JobErrorMessage"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobErrorMessagesList:
    return [item for item in data if item is not None]
