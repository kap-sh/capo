"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferTargetAgreementIntentString``."""

from typing import Literal, TypeAlias, cast

PrincipalOfferTargetAgreementIntentString: TypeAlias = Literal["Amend",]


# --- restJson1 ser/de ---
def serialize_json(value: PrincipalOfferTargetAgreementIntentString) -> str:
    return value


def deserialize_json(data: str) -> PrincipalOfferTargetAgreementIntentString:
    return cast(PrincipalOfferTargetAgreementIntentString, data)
