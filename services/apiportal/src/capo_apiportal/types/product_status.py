"""Generated from Smithy shape ``com.amazonaws.apiportal#ProductStatus``."""

from typing import Literal, TypeAlias, cast

"""Whether the product's member APIs match its apiSelectionConfiguration. ACTIVE - membership matches. The only status a CUSTOM product reports. IN_PROGRESS - ruleFilters changed and membership is still being evaluated. FAILED - evaluation could not finish and membership is incomplete; failureReason says why."""
ProductStatus: TypeAlias = Literal[
    "ACTIVE",
    "IN_PROGRESS",
    "FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: ProductStatus) -> str:
    return value


def deserialize_json(data: str) -> ProductStatus:
    return cast(ProductStatus, data)
