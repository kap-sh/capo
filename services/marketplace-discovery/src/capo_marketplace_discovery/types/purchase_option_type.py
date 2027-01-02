"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PurchaseOptionType``."""

from typing import Literal, TypeAlias, cast

PurchaseOptionType: TypeAlias = Literal[
    "OFFER",
    "OFFERSET",
    "PRINCIPAL_OFFER",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PurchaseOptionType:
    return cast(PurchaseOptionType, data)
