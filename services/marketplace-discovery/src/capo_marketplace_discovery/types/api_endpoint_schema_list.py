"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiEndpointSchemaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.api_endpoint_schema

ApiEndpointSchemaList: TypeAlias = list[
    "capo_marketplace_discovery.types.api_endpoint_schema.ApiEndpointSchema"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApiEndpointSchemaList:
    import capo_marketplace_discovery.types.api_endpoint_schema

    out: ApiEndpointSchemaList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.api_endpoint_schema._deserialize_json(item)
        )
    return out
