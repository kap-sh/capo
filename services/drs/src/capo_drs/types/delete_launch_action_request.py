"""Generated from Smithy shape ``com.amazonaws.drs#DeleteLaunchActionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_drs.types.launch_action_id
    import capo_drs.types.launch_action_resource_id


class DeleteLaunchActionRequest(TypedDict, closed=True):
    resource_id: "capo_drs.types.launch_action_resource_id.LaunchActionResourceId"
    action_id: "capo_drs.types.launch_action_id.LaunchActionId"


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteLaunchActionRequest) -> dict:
    out: dict = {}
    out["resourceId"] = value["resource_id"]
    out["actionId"] = value["action_id"]
    return out
