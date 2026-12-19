"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiEndpointUrlParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.api_endpoint_url_parameter

ApiEndpointUrlParameterList: TypeAlias = list[
    "capo_marketplace_discovery.types.api_endpoint_url_parameter.ApiEndpointUrlParameter"
]


# --- restJson1 ser/de ---
def serialize_json(value: ApiEndpointUrlParameterList) -> list:
    import capo_marketplace_discovery.types.api_endpoint_url_parameter

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.api_endpoint_url_parameter.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> ApiEndpointUrlParameterList:
    import capo_marketplace_discovery.types.api_endpoint_url_parameter

    out: ApiEndpointUrlParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.api_endpoint_url_parameter.deserialize_json(
                item
            )
        )
    return out
