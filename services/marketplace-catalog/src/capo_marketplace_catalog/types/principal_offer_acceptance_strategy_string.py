"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferAcceptanceStrategyString``."""

from typing import Literal, TypeAlias, cast

PrincipalOfferAcceptanceStrategyString: TypeAlias = Literal["AutoAcceptance",]


# --- restJson1 ser/de ---
def _serialize_json(value: PrincipalOfferAcceptanceStrategyString) -> str:
    return value


def _deserialize_json(data: str) -> PrincipalOfferAcceptanceStrategyString:
    return cast(PrincipalOfferAcceptanceStrategyString, data)
