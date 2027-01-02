"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#SourceConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.source_configuration

SourceConfigurations: TypeAlias = list[
    "capo_iottwinmaker.types.source_configuration.SourceConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SourceConfigurations) -> list:
    import capo_iottwinmaker.types.source_configuration

    out: list = []
    for item in value:
        out.append(capo_iottwinmaker.types.source_configuration._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SourceConfigurations:
    import capo_iottwinmaker.types.source_configuration

    out: SourceConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iottwinmaker.types.source_configuration._deserialize_json(item))
    return out
