"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ComponentConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.component_configuration

ComponentConfigurationList: TypeAlias = list[
    "capo_imagebuilder.types.component_configuration.ComponentConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ComponentConfigurationList) -> list:
    import capo_imagebuilder.types.component_configuration

    out: list = []
    for item in value:
        out.append(
            capo_imagebuilder.types.component_configuration._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> ComponentConfigurationList:
    import capo_imagebuilder.types.component_configuration

    out: ComponentConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.component_configuration._deserialize_json(item)
        )
    return out
