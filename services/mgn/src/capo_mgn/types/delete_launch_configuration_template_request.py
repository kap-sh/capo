"""Generated from Smithy shape ``com.amazonaws.mgn#DeleteLaunchConfigurationTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.launch_configuration_template_id


class DeleteLaunchConfigurationTemplateRequest(TypedDict, closed=True):
    launch_configuration_template_id: (
        "capo_mgn.types.launch_configuration_template_id.LaunchConfigurationTemplateID"
    )
    """<p>ID of resource to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteLaunchConfigurationTemplateRequest) -> dict:
    out: dict = {}
    out["launchConfigurationTemplateID"] = value["launch_configuration_template_id"]
    return out
