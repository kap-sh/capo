"""Generated from Smithy shape ``com.amazonaws.apiportal#DiscoveryStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.discovery_status

DiscoveryStatusList: TypeAlias = list[
    "capo_apiportal.types.discovery_status.DiscoveryStatus"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DiscoveryStatusList:
    import capo_apiportal.types.discovery_status

    out: DiscoveryStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apiportal.types.discovery_status._deserialize_json(item))
    return out
