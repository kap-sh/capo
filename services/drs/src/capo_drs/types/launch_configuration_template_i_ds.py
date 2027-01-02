"""Generated from Smithy shape ``com.amazonaws.drs#LaunchConfigurationTemplateIDs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.launch_configuration_template_id

LaunchConfigurationTemplateIDs: TypeAlias = list[
    "capo_drs.types.launch_configuration_template_id.LaunchConfigurationTemplateID"
]


# --- restJson1 ser/de ---
def _serialize_json(value: LaunchConfigurationTemplateIDs) -> list:
    return list(value)
