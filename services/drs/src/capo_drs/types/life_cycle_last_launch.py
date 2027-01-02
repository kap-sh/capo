"""Generated from Smithy shape ``com.amazonaws.drs#LifeCycleLastLaunch``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.launch_status
    import capo_drs.types.life_cycle_last_launch_initiated


class LifeCycleLastLaunch(TypedDict, closed=True):
    initiated: NotRequired[
        "capo_drs.types.life_cycle_last_launch_initiated.LifeCycleLastLaunchInitiated"
    ]
    """<p>An object containing information regarding the initiation of the last launch of a Source Server.</p>"""
    status: NotRequired["capo_drs.types.launch_status.LaunchStatus"]
    """<p>Status of Source Server's last launch.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LifeCycleLastLaunch:
    out: LifeCycleLastLaunch = {}  # type: ignore[typeddict-item]
    if data.get("initiated") is not None:
        import capo_drs.types.life_cycle_last_launch_initiated

        out["initiated"] = (
            capo_drs.types.life_cycle_last_launch_initiated._deserialize_json(
                data["initiated"]
            )
        )
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
