"""Generated from Smithy shape ``com.amazonaws.connect#PersistentConnectionConfigs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.persistent_connection_config

PersistentConnectionConfigs: TypeAlias = list[
    "capo_connect.types.persistent_connection_config.PersistentConnectionConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PersistentConnectionConfigs) -> list:
    import capo_connect.types.persistent_connection_config

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.persistent_connection_config._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> PersistentConnectionConfigs:
    import capo_connect.types.persistent_connection_config

    out: PersistentConnectionConfigs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.persistent_connection_config._deserialize_json(item)
        )
    return out
