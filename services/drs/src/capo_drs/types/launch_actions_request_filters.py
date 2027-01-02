"""Generated from Smithy shape ``com.amazonaws.drs#LaunchActionsRequestFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.launch_action_ids


class LaunchActionsRequestFilters(TypedDict, closed=True):
    action_ids: NotRequired["capo_drs.types.launch_action_ids.LaunchActionIds"]
    """<p>Launch actions Ids.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LaunchActionsRequestFilters) -> dict:
    out: dict = {}
    if "action_ids" in value:
        import capo_drs.types.launch_action_ids

        out["actionIds"] = capo_drs.types.launch_action_ids._serialize_json(
            value["action_ids"]
        )
    return out
