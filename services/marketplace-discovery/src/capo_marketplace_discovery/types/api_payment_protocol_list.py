"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiPaymentProtocolList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.api_payment_protocol

ApiPaymentProtocolList: TypeAlias = list[
    "capo_marketplace_discovery.types.api_payment_protocol.ApiPaymentProtocol"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApiPaymentProtocolList:
    import capo_marketplace_discovery.types.api_payment_protocol

    out: ApiPaymentProtocolList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.api_payment_protocol._deserialize_json(
                item
            )
        )
    return out
