"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PurchaseOptionBadgeType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a purchase option badge. This field has one of the following values:</p> <dl> <dt>AMENDMENT</dt> <dd> <p>The purchase option amends an existing agreement.</p> </dd> <dt>AUTO_RENEW</dt> <dd> <p>The purchase option includes auto-renewal terms that the seller configured.</p> </dd> <dt>FUTURE_DATED</dt> <dd> <p>The purchase option is future-dated.</p> </dd> <dt>PRIVATE_PRICING</dt> <dd> <p>The purchase option has private pricing.</p> </dd> <dt>REPLACEMENT_OFFER</dt> <dd> <p>The purchase option replaces an existing agreement.</p> </dd> </dl>"""
PurchaseOptionBadgeType: TypeAlias = Literal[
    "PRIVATE_PRICING",
    "FUTURE_DATED",
    "REPLACEMENT_OFFER",
    "AUTO_RENEW",
    "AMENDMENT",
]


# --- restJson1 ser/de ---
def serialize_json(value: PurchaseOptionBadgeType) -> str:
    return value


def deserialize_json(data: str) -> PurchaseOptionBadgeType:
    return cast(PurchaseOptionBadgeType, data)
