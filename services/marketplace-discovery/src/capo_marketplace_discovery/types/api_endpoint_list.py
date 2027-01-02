"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiEndpointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.api_endpoint

ApiEndpointList: TypeAlias = list[
    "capo_marketplace_discovery.types.api_endpoint.ApiEndpoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApiEndpointList:
    import capo_marketplace_discovery.types.api_endpoint

    out: ApiEndpointList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.api_endpoint._deserialize_json(item)
        )
    return out
