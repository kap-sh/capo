"""Generated from Smithy shape ``com.amazonaws.imagebuilder#LaunchTemplateConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.launch_template_configuration

LaunchTemplateConfigurationList: TypeAlias = list[
    "capo_imagebuilder.types.launch_template_configuration.LaunchTemplateConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: LaunchTemplateConfigurationList) -> list:
    import capo_imagebuilder.types.launch_template_configuration

    out: list = []
    for item in value:
        out.append(
            capo_imagebuilder.types.launch_template_configuration._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> LaunchTemplateConfigurationList:
    import capo_imagebuilder.types.launch_template_configuration

    out: LaunchTemplateConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.launch_template_configuration._deserialize_json(
                item
            )
        )
    return out
