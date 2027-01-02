"""Generated from Smithy shape ``com.amazonaws.simspaceweaver#SimulationClock``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_simspaceweaver.types.clock_status
    import capo_simspaceweaver.types.clock_target_status


class SimulationClock(TypedDict, closed=True):
    status: NotRequired["capo_simspaceweaver.types.clock_status.ClockStatus"]
    """<p>The current status of the simulation clock.</p>"""
    target_status: NotRequired[
        "capo_simspaceweaver.types.clock_target_status.ClockTargetStatus"
    ]
    """<p>The desired status of the simulation clock.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SimulationClock:
    out: SimulationClock = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("TargetStatus") is not None:
        out["target_status"] = data["TargetStatus"]
    return out
