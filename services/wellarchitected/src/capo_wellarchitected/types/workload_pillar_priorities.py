"""Generated from Smithy shape ``com.amazonaws.wellarchitected#WorkloadPillarPriorities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.pillar_id

WorkloadPillarPriorities: TypeAlias = list[
    "capo_wellarchitected.types.pillar_id.PillarId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: WorkloadPillarPriorities) -> list:
    return list(value)


def _deserialize_json(data: list) -> WorkloadPillarPriorities:
    return [item for item in data if item is not None]
