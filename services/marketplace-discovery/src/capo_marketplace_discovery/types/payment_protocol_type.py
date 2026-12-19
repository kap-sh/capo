"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PaymentProtocolType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of payment protocol.</p> <dl> <dt>X402</dt> <dd> <p>The x402 payment protocol.</p> </dd> </dl>"""
PaymentProtocolType: TypeAlias = Literal["X402",]


# --- restJson1 ser/de ---
def serialize_json(value: PaymentProtocolType) -> str:
    return value


def deserialize_json(data: str) -> PaymentProtocolType:
    return cast(PaymentProtocolType, data)
