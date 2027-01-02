"""Generated from Smithy shape ``com.amazonaws.appmonetization#BillingCycle``."""

from typing import Literal, TypeAlias, cast

"""How often a plan or subscription bills."""
BillingCycle: TypeAlias = Literal[
    "MONTHLY",
    "ANNUAL",
    "ONE_TIME",
]


# --- restJson1 ser/de ---
def _serialize_json(value: BillingCycle) -> str:
    return value


def _deserialize_json(data: str) -> BillingCycle:
    return cast(BillingCycle, data)
