"""Generated from Smithy shape ``com.amazonaws.simspaceweaver#DeleteSimulationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_simspaceweaver.types.sim_space_weaver_resource_name


class DeleteSimulationInput(TypedDict, closed=True):
    simulation: "capo_simspaceweaver.types.sim_space_weaver_resource_name.SimSpaceWeaverResourceName"
    """<p>The name of the simulation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteSimulationInput) -> dict:
    out: dict = {}
    return out
