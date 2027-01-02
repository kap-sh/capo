"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PaymentProtocolList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.payment_protocol

PaymentProtocolList: TypeAlias = list[
    "capo_marketplace_discovery.types.payment_protocol.PaymentProtocol"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PaymentProtocolList:
    import capo_marketplace_discovery.types.payment_protocol

    out: PaymentProtocolList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.payment_protocol._deserialize_json(item)
        )
    return out
