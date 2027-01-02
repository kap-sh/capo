"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#HelmOperatingSystemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.helm_operating_system

HelmOperatingSystemList: TypeAlias = list[
    "capo_marketplace_discovery.types.helm_operating_system.HelmOperatingSystem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HelmOperatingSystemList:
    import capo_marketplace_discovery.types.helm_operating_system

    out: HelmOperatingSystemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.helm_operating_system._deserialize_json(
                item
            )
        )
    return out
