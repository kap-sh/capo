"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferSortBy``."""

from typing import Literal, TypeAlias

PrincipalOfferSortBy: TypeAlias = Literal[
    "EntityId",
    "Name",
    "ReleaseDate",
    "AvailabilityEndDate",
    "BuyerAccounts",
    "State",
    "LastModifiedDate",
    "TargetAgreementId",
    "TargetAgreementIntent",
    "AcceptanceStrategy",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PrincipalOfferSortBy) -> str:
    return value
