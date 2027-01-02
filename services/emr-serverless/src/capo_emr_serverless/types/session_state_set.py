"""Generated from Smithy shape ``com.amazonaws.emrserverless#SessionStateSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr_serverless.types.session_state

SessionStateSet: TypeAlias = list[
    "capo_emr_serverless.types.session_state.SessionState"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SessionStateSet) -> list:
    return list(value)
