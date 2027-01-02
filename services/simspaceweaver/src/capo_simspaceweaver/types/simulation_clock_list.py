"""Generated from Smithy shape ``com.amazonaws.simspaceweaver#SimulationClockList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_simspaceweaver.types.simulation_clock

SimulationClockList: TypeAlias = list[
    "capo_simspaceweaver.types.simulation_clock.SimulationClock"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SimulationClockList:
    import capo_simspaceweaver.types.simulation_clock

    out: SimulationClockList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_simspaceweaver.types.simulation_clock._deserialize_json(item))
    return out
