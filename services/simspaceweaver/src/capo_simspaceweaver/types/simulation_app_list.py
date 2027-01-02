"""Generated from Smithy shape ``com.amazonaws.simspaceweaver#SimulationAppList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_simspaceweaver.types.simulation_app_metadata

SimulationAppList: TypeAlias = list[
    "capo_simspaceweaver.types.simulation_app_metadata.SimulationAppMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SimulationAppList:
    import capo_simspaceweaver.types.simulation_app_metadata

    out: SimulationAppList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_simspaceweaver.types.simulation_app_metadata._deserialize_json(item)
        )
    return out
