"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiIntegrationProtocolList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.api_integration_protocol

ApiIntegrationProtocolList: TypeAlias = list[
    "capo_marketplace_discovery.types.api_integration_protocol.ApiIntegrationProtocol"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApiIntegrationProtocolList:
    import capo_marketplace_discovery.types.api_integration_protocol

    out: ApiIntegrationProtocolList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.api_integration_protocol._deserialize_json(
                item
            )
        )
    return out
