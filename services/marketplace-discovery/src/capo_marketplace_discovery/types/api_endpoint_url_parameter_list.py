"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiEndpointUrlParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.api_endpoint_url_parameter

ApiEndpointUrlParameterList: TypeAlias = list[
    "capo_marketplace_discovery.types.api_endpoint_url_parameter.ApiEndpointUrlParameter"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApiEndpointUrlParameterList:
    import capo_marketplace_discovery.types.api_endpoint_url_parameter

    out: ApiEndpointUrlParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.api_endpoint_url_parameter._deserialize_json(
                item
            )
        )
    return out
