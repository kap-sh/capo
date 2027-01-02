"""Generated from Smithy shape ``com.amazonaws.connect#AutoAcceptConfigs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.auto_accept_config

AutoAcceptConfigs: TypeAlias = list[
    "capo_connect.types.auto_accept_config.AutoAcceptConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AutoAcceptConfigs) -> list:
    import capo_connect.types.auto_accept_config

    out: list = []
    for item in value:
        out.append(capo_connect.types.auto_accept_config._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AutoAcceptConfigs:
    import capo_connect.types.auto_accept_config

    out: AutoAcceptConfigs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.auto_accept_config._deserialize_json(item))
    return out
