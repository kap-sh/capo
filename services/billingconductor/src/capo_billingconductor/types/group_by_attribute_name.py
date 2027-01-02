"""Generated from Smithy shape ``com.amazonaws.billingconductor#GroupByAttributeName``."""

from typing import Literal, TypeAlias

GroupByAttributeName: TypeAlias = Literal[
    "PRODUCT_NAME",
    "BILLING_PERIOD",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GroupByAttributeName) -> str:
    return value
