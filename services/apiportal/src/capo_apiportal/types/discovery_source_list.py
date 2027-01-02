"""Generated from Smithy shape ``com.amazonaws.apiportal#DiscoverySourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.discovery_source

DiscoverySourceList: TypeAlias = list[
    "capo_apiportal.types.discovery_source.DiscoverySource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DiscoverySourceList:
    import capo_apiportal.types.discovery_source

    out: DiscoverySourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apiportal.types.discovery_source._deserialize_json(item))
    return out
