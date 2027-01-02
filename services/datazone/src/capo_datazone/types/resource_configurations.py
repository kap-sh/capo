"""Generated from Smithy shape ``com.amazonaws.datazone#ResourceConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.resource_configuration

ResourceConfigurations: TypeAlias = list[
    "capo_datazone.types.resource_configuration.ResourceConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceConfigurations:
    import capo_datazone.types.resource_configuration

    out: ResourceConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.resource_configuration._deserialize_json(item))
    return out
