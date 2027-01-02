"""Generated from Smithy shape ``com.amazonaws.drs#StartFailbackRequestRecoveryInstanceIDs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.recovery_instance_id

StartFailbackRequestRecoveryInstanceIDs: TypeAlias = list[
    "capo_drs.types.recovery_instance_id.RecoveryInstanceID"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StartFailbackRequestRecoveryInstanceIDs) -> list:
    return list(value)
