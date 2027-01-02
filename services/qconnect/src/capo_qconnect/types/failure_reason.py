"""Generated from Smithy shape ``com.amazonaws.qconnect#FailureReason``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.non_empty_string

FailureReason: TypeAlias = list["capo_qconnect.types.non_empty_string.NonEmptyString"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FailureReason:
    return [item for item in data if item is not None]
