"""Generated from Smithy shape ``com.amazonaws.imagebuilder#FastLaunchConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.fast_launch_configuration

FastLaunchConfigurationList: TypeAlias = list[
    "capo_imagebuilder.types.fast_launch_configuration.FastLaunchConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FastLaunchConfigurationList) -> list:
    import capo_imagebuilder.types.fast_launch_configuration

    out: list = []
    for item in value:
        out.append(
            capo_imagebuilder.types.fast_launch_configuration._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> FastLaunchConfigurationList:
    import capo_imagebuilder.types.fast_launch_configuration

    out: FastLaunchConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.fast_launch_configuration._deserialize_json(item)
        )
    return out
