"""Generated from Smithy shape ``com.amazonaws.appmonetization#AdditionalAppEligibility``."""

from typing import Literal, TypeAlias, cast

"""Whether a payment registration can take a further app, and if not, why. A registration with no app bound can always take its first one whatever this value; it governs the second and later apps."""
AdditionalAppEligibility: TypeAlias = Literal[
    "ELIGIBLE",
    "ONBOARDING_INCOMPLETE",
    "IDENTITY_PENDING",
    "REGISTRATION_FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: AdditionalAppEligibility) -> str:
    return value


def deserialize_json(data: str) -> AdditionalAppEligibility:
    return cast(AdditionalAppEligibility, data)
