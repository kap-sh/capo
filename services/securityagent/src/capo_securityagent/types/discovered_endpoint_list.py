"""Generated from Smithy shape ``com.amazonaws.securityagent#DiscoveredEndpointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.discovered_endpoint

DiscoveredEndpointList: TypeAlias = list[
    "capo_securityagent.types.discovered_endpoint.DiscoveredEndpoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DiscoveredEndpointList:
    import capo_securityagent.types.discovered_endpoint

    out: DiscoveredEndpointList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.discovered_endpoint._deserialize_json(item))
    return out
