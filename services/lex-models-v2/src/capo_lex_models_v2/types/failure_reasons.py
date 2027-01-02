"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#FailureReasons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.failure_reason

FailureReasons: TypeAlias = list[
    "capo_lex_models_v2.types.failure_reason.FailureReason"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FailureReasons:
    return [item for item in data if item is not None]
