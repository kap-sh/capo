"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ModuleConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rtbfabric.types.module_configuration

ModuleConfigurationList: TypeAlias = list[
    "capo_rtbfabric.types.module_configuration.ModuleConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ModuleConfigurationList) -> list:
    import capo_rtbfabric.types.module_configuration

    out: list = []
    for item in value:
        out.append(capo_rtbfabric.types.module_configuration._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ModuleConfigurationList:
    import capo_rtbfabric.types.module_configuration

    out: ModuleConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rtbfabric.types.module_configuration._deserialize_json(item))
    return out
