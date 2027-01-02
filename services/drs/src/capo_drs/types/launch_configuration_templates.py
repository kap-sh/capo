"""Generated from Smithy shape ``com.amazonaws.drs#LaunchConfigurationTemplates``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.launch_configuration_template

LaunchConfigurationTemplates: TypeAlias = list[
    "capo_drs.types.launch_configuration_template.LaunchConfigurationTemplate"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LaunchConfigurationTemplates:
    import capo_drs.types.launch_configuration_template

    out: LaunchConfigurationTemplates = []
    for item in data:
        if item is None:
            continue
        out.append(capo_drs.types.launch_configuration_template._deserialize_json(item))
    return out


def _redact_sensitive(value: LaunchConfigurationTemplates) -> list[Any]:
    import capo_drs.types.launch_configuration_template

    return [
        capo_drs.types.launch_configuration_template._redact_sensitive(item)
        for item in value
    ]
