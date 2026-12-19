"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiEndpointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.api_endpoint

ApiEndpointList: TypeAlias = list[
    "capo_marketplace_discovery.types.api_endpoint.ApiEndpoint"
]


# --- restJson1 ser/de ---
def serialize_json(value: ApiEndpointList) -> list:
    import capo_marketplace_discovery.types.api_endpoint

    out: list = []
    for item in value:
        out.append(capo_marketplace_discovery.types.api_endpoint.serialize_json(item))
    return out


def deserialize_json(data: list) -> ApiEndpointList:
    import capo_marketplace_discovery.types.api_endpoint

    out: ApiEndpointList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_marketplace_discovery.types.api_endpoint.deserialize_json(item))
    return out
