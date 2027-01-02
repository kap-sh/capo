"""Generated from Smithy shape ``com.amazonaws.drs#RecoveryInstanceDisks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.recovery_instance_disk

RecoveryInstanceDisks: TypeAlias = list[
    "capo_drs.types.recovery_instance_disk.RecoveryInstanceDisk"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecoveryInstanceDisks:
    import capo_drs.types.recovery_instance_disk

    out: RecoveryInstanceDisks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_drs.types.recovery_instance_disk._deserialize_json(item))
    return out
