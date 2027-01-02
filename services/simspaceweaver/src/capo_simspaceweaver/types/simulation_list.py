"""Generated from Smithy shape ``com.amazonaws.simspaceweaver#SimulationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_simspaceweaver.types.simulation_metadata

SimulationList: TypeAlias = list[
    "capo_simspaceweaver.types.simulation_metadata.SimulationMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SimulationList:
    import capo_simspaceweaver.types.simulation_metadata

    out: SimulationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_simspaceweaver.types.simulation_metadata._deserialize_json(item)
        )
    return out
