"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferSortBy``."""

from typing import Literal, TypeAlias, cast

OfferSortBy: TypeAlias = Literal[
    "EntityId",
    "Name",
    "ProductId",
    "ResaleAuthorizationId",
    "SubsidiaryAuthorizationId",
    "ReleaseDate",
    "AvailabilityEndDate",
    "BuyerAccounts",
    "State",
    "Targeting",
    "LastModifiedDate",
    "OfferSetId",
    "TargetAgreementId",
    "TargetAgreementIntent",
    "CreatedBySource",
]


# --- restJson1 ser/de ---
def serialize_json(value: OfferSortBy) -> str:
    return value


def deserialize_json(data: str) -> OfferSortBy:
    return cast(OfferSortBy, data)
