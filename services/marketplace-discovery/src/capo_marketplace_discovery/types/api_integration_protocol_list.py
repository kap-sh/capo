"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiIntegrationProtocolList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.api_integration_protocol

ApiIntegrationProtocolList: TypeAlias = list[
    "capo_marketplace_discovery.types.api_integration_protocol.ApiIntegrationProtocol"
]


# --- restJson1 ser/de ---
def serialize_json(value: ApiIntegrationProtocolList) -> list:
    import capo_marketplace_discovery.types.api_integration_protocol

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.api_integration_protocol.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> ApiIntegrationProtocolList:
    import capo_marketplace_discovery.types.api_integration_protocol

    out: ApiIntegrationProtocolList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.api_integration_protocol.deserialize_json(
                item
            )
        )
    return out
