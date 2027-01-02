"""Generated from Smithy shape ``com.amazonaws.mgn#LaunchConfigurationTemplateIDs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.launch_configuration_template_id

LaunchConfigurationTemplateIDs: TypeAlias = list[
    "capo_mgn.types.launch_configuration_template_id.LaunchConfigurationTemplateID"
]


# --- restJson1 ser/de ---
def _serialize_json(value: LaunchConfigurationTemplateIDs) -> list:
    return list(value)
