"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ContainerOperatingSystemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.container_operating_system

ContainerOperatingSystemList: TypeAlias = list[
    "capo_marketplace_discovery.types.container_operating_system.ContainerOperatingSystem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContainerOperatingSystemList:
    import capo_marketplace_discovery.types.container_operating_system

    out: ContainerOperatingSystemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.container_operating_system._deserialize_json(
                item
            )
        )
    return out
