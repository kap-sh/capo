"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferSortBy``."""

from typing import Literal, TypeAlias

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
def _serialize_json(value: OfferSortBy) -> str:
    return value
