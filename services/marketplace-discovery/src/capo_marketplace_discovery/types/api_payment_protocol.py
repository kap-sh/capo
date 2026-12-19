"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiPaymentProtocol``."""

from typing import Literal, TypeAlias, cast

"""<p>A payment protocol that an agentic commerce fulfillment option accepts.</p> <dl> <dt>X402</dt> <dd> <p>The x402 protocol.</p> </dd> </dl>"""
ApiPaymentProtocol: TypeAlias = Literal["X402",]


# --- restJson1 ser/de ---
def serialize_json(value: ApiPaymentProtocol) -> str:
    return value


def deserialize_json(data: str) -> ApiPaymentProtocol:
    return cast(ApiPaymentProtocol, data)
