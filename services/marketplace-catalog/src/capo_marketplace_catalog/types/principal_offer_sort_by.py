"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferSortBy``."""

from typing import Literal, TypeAlias, cast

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
def serialize_json(value: PrincipalOfferSortBy) -> str:
    return value


def deserialize_json(data: str) -> PrincipalOfferSortBy:
    return cast(PrincipalOfferSortBy, data)
