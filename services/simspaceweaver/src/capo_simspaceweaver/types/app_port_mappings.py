"""Generated from Smithy shape ``com.amazonaws.simspaceweaver#AppPortMappings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_simspaceweaver.types.simulation_app_port_mapping

AppPortMappings: TypeAlias = list[
    "capo_simspaceweaver.types.simulation_app_port_mapping.SimulationAppPortMapping"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AppPortMappings:
    import capo_simspaceweaver.types.simulation_app_port_mapping

    out: AppPortMappings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_simspaceweaver.types.simulation_app_port_mapping._deserialize_json(
                item
            )
        )
    return out
