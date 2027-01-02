"""Generated from Smithy shape ``com.amazonaws.datazone#Configurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.configuration

Configurations: TypeAlias = list["capo_datazone.types.configuration.Configuration"]


# --- restJson1 ser/de ---
def _serialize_json(value: Configurations) -> list:
    import capo_datazone.types.configuration

    out: list = []
    for item in value:
        out.append(capo_datazone.types.configuration._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Configurations:
    import capo_datazone.types.configuration

    out: Configurations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.configuration._deserialize_json(item))
    return out
