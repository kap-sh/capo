"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferTargetAgreementIntentString``."""

from typing import Literal, TypeAlias, cast

OfferTargetAgreementIntentString: TypeAlias = Literal[
    "Renew",
    "Amend",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OfferTargetAgreementIntentString) -> str:
    return value


def _deserialize_json(data: str) -> OfferTargetAgreementIntentString:
    return cast(OfferTargetAgreementIntentString, data)
