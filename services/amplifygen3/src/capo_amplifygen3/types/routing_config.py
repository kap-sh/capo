"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RoutingConfig``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.routing_config_entry

RoutingConfig: TypeAlias = list[
    "capo_amplifygen3.types.routing_config_entry.RoutingConfigEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RoutingConfig) -> list:
    import capo_amplifygen3.types.routing_config_entry

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.routing_config_entry._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RoutingConfig:
    import capo_amplifygen3.types.routing_config_entry

    out: RoutingConfig = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.routing_config_entry._deserialize_json(item))
    return out
