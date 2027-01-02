"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ResaleAuthorizationSortBy``."""

from typing import Literal, TypeAlias

ResaleAuthorizationSortBy: TypeAlias = Literal[
    "EntityId",
    "Name",
    "ProductId",
    "ProductName",
    "ManufacturerAccountId",
    "ManufacturerLegalName",
    "ResellerAccountID",
    "ResellerLegalName",
    "Status",
    "OfferExtendedStatus",
    "CreatedDate",
    "AvailabilityEndDate",
    "LastModifiedDate",
    "ResellerRole",
    "SourceAuthorization",
    "IssuerAccountId",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResaleAuthorizationSortBy) -> str:
    return value
