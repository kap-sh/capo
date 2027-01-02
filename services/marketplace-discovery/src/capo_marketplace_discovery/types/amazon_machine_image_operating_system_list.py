"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#AmazonMachineImageOperatingSystemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.amazon_machine_image_operating_system

AmazonMachineImageOperatingSystemList: TypeAlias = list[
    "capo_marketplace_discovery.types.amazon_machine_image_operating_system.AmazonMachineImageOperatingSystem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AmazonMachineImageOperatingSystemList:
    import capo_marketplace_discovery.types.amazon_machine_image_operating_system

    out: AmazonMachineImageOperatingSystemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.amazon_machine_image_operating_system._deserialize_json(
                item
            )
        )
    return out
