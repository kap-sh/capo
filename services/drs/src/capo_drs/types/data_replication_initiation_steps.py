"""Generated from Smithy shape ``com.amazonaws.drs#DataReplicationInitiationSteps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.data_replication_initiation_step

DataReplicationInitiationSteps: TypeAlias = list[
    "capo_drs.types.data_replication_initiation_step.DataReplicationInitiationStep"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataReplicationInitiationSteps:
    import capo_drs.types.data_replication_initiation_step

    out: DataReplicationInitiationSteps = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_drs.types.data_replication_initiation_step._deserialize_json(item)
        )
    return out
