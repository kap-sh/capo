"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PaymentProtocolList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.payment_protocol

PaymentProtocolList: TypeAlias = list[
    "capo_marketplace_discovery.types.payment_protocol.PaymentProtocol"
]


# --- restJson1 ser/de ---
def serialize_json(value: PaymentProtocolList) -> list:
    import capo_marketplace_discovery.types.payment_protocol

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.payment_protocol.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> PaymentProtocolList:
    import capo_marketplace_discovery.types.payment_protocol

    out: PaymentProtocolList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.payment_protocol.deserialize_json(item)
        )
    return out
