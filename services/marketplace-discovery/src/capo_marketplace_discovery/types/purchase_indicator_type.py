"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PurchaseIndicatorType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of purchase condition that applies to a product or listing. This field has one of the following values:</p> <dl> <dt>AVAILABLE_FOR_USE_WITHOUT_SUBSCRIPTION</dt> <dd> <p>Indicates the product can be used without a subscription.</p> </dd> <dt>NOT_AVAILABLE_FOR_SUBSCRIPTION</dt> <dd> <p>Indicates the product is not available for new subscriptions.</p> </dd> </dl>"""
PurchaseIndicatorType: TypeAlias = Literal[
    "NOT_AVAILABLE_FOR_SUBSCRIPTION",
    "AVAILABLE_FOR_USE_WITHOUT_SUBSCRIPTION",
]


# --- restJson1 ser/de ---
def serialize_json(value: PurchaseIndicatorType) -> str:
    return value


def deserialize_json(data: str) -> PurchaseIndicatorType:
    return cast(PurchaseIndicatorType, data)
