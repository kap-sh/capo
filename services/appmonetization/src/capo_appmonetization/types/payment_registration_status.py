"""Generated from Smithy shape ``com.amazonaws.appmonetization#PaymentRegistrationStatus``."""

from typing import Literal, TypeAlias, cast

"""Onboarding status of a payment registration. PENDING until hosted onboarding completes, then ACTIVE. FAILED when the registration can't collect payments."""
PaymentRegistrationStatus: TypeAlias = Literal[
    "ACTIVE",
    "PENDING",
    "FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PaymentRegistrationStatus:
    return cast(PaymentRegistrationStatus, data)
