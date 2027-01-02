"""Generated from Smithy shape ``com.amazonaws.codecatalyst#IdeConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecatalyst.types.ide_configuration

IdeConfigurationList: TypeAlias = list[
    "capo_codecatalyst.types.ide_configuration.IdeConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IdeConfigurationList) -> list:
    import capo_codecatalyst.types.ide_configuration

    out: list = []
    for item in value:
        out.append(capo_codecatalyst.types.ide_configuration._serialize_json(item))
    return out


def _deserialize_json(data: list) -> IdeConfigurationList:
    import capo_codecatalyst.types.ide_configuration

    out: IdeConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecatalyst.types.ide_configuration._deserialize_json(item))
    return out
