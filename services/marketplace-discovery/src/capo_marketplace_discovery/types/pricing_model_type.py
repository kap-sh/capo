"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PricingModelType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a pricing model. This field has one of the following values:</p> <dl> <dt>BYOL</dt> <dd> <p>You bring your own license to use the product.</p> </dd> <dt>CONTRACT</dt> <dd> <p>You pay in advance for the use of the product, or on a flexible payment schedule. You can also pay for additional usage beyond the contract.</p> </dd> <dt>FREE</dt> <dd> <p>You pay nothing for the product. No pricing term or payment schedule term has a non-zero rate.</p> </dd> <dt>USAGE</dt> <dd> <p>You pay for your usage of the product.</p> </dd> </dl>"""
PricingModelType: TypeAlias = Literal[
    "USAGE",
    "CONTRACT",
    "BYOL",
    "FREE",
]


# --- restJson1 ser/de ---
def serialize_json(value: PricingModelType) -> str:
    return value


def deserialize_json(data: str) -> PricingModelType:
    return cast(PricingModelType, data)
