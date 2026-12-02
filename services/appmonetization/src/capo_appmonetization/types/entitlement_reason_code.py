"""Generated from Smithy shape ``com.amazonaws.appmonetization#EntitlementReasonCode``."""

from typing import Literal, TypeAlias, cast

"""The reason code for an entitlement decision."""
EntitlementReasonCode: TypeAlias = Literal[
    "ALLOWED",
    "WITHIN_QUOTA",
    "NO_QUOTA_RESTRICTION",
    "OVERAGE_ACCRUING",
    "SERVICE_DEGRADED",
    "PAYMENT_PAST_DUE",
    "COVERED_BY_PURCHASED_UNITS",
    "NO_SUBSCRIPTION",
    "SUBSCRIPTION_INACTIVE",
    "CAPABILITY_NOT_INCLUDED",
    "QUOTA_EXCEEDED",
    "SUBSCRIPTION_SUSPENDED",
    "OUT_OF_UNITS",
]


# --- restJson1 ser/de ---
def serialize_json(value: EntitlementReasonCode) -> str:
    return value


def deserialize_json(data: str) -> EntitlementReasonCode:
    return cast(EntitlementReasonCode, data)
