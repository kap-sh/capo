"""Generated from Smithy shape ``com.amazonaws.mgn#RemoveTemplateActionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.action_id
    import capo_mgn.types.launch_configuration_template_id


class RemoveTemplateActionRequest(TypedDict, closed=True):
    launch_configuration_template_id: (
        "capo_mgn.types.launch_configuration_template_id.LaunchConfigurationTemplateID"
    )
    """<p>Launch configuration template ID of the post migration custom action to remove.</p>"""
    action_id: "capo_mgn.types.action_id.ActionID"
    """<p>Template post migration custom action ID to remove.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RemoveTemplateActionRequest) -> dict:
    out: dict = {}
    out["launchConfigurationTemplateID"] = value["launch_configuration_template_id"]
    out["actionID"] = value["action_id"]
    return out
