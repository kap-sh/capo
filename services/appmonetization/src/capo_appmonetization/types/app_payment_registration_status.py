"""Generated from Smithy shape ``com.amazonaws.appmonetization#AppPaymentRegistrationStatus``."""

from typing import Literal, TypeAlias, cast

"""Onboarding status of an app's payment registration."""
AppPaymentRegistrationStatus: TypeAlias = Literal[
    "ACTIVE",
    "PENDING",
    "FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AppPaymentRegistrationStatus:
    return cast(AppPaymentRegistrationStatus, data)
