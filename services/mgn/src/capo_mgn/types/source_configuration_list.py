"""Generated from Smithy shape ``com.amazonaws.mgn#SourceConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.source_configuration

SourceConfigurationList: TypeAlias = list[
    "capo_mgn.types.source_configuration.SourceConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SourceConfigurationList) -> list:
    import capo_mgn.types.source_configuration

    out: list = []
    for item in value:
        out.append(capo_mgn.types.source_configuration._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SourceConfigurationList:
    import capo_mgn.types.source_configuration

    out: SourceConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.source_configuration._deserialize_json(item))
    return out
