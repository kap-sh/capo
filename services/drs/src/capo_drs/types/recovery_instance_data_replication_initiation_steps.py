"""Generated from Smithy shape ``com.amazonaws.drs#RecoveryInstanceDataReplicationInitiationSteps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.recovery_instance_data_replication_initiation_step

RecoveryInstanceDataReplicationInitiationSteps: TypeAlias = list[
    "capo_drs.types.recovery_instance_data_replication_initiation_step.RecoveryInstanceDataReplicationInitiationStep"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecoveryInstanceDataReplicationInitiationSteps:
    import capo_drs.types.recovery_instance_data_replication_initiation_step

    out: RecoveryInstanceDataReplicationInitiationSteps = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_drs.types.recovery_instance_data_replication_initiation_step._deserialize_json(
                item
            )
        )
    return out
