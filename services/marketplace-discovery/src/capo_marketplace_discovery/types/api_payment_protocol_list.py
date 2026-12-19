"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiPaymentProtocolList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.api_payment_protocol

ApiPaymentProtocolList: TypeAlias = list[
    "capo_marketplace_discovery.types.api_payment_protocol.ApiPaymentProtocol"
]


# --- restJson1 ser/de ---
def serialize_json(value: ApiPaymentProtocolList) -> list:
    import capo_marketplace_discovery.types.api_payment_protocol

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.api_payment_protocol.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> ApiPaymentProtocolList:
    import capo_marketplace_discovery.types.api_payment_protocol

    out: ApiPaymentProtocolList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.api_payment_protocol.deserialize_json(item)
        )
    return out
