"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#UseCaseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.listing_use_case

UseCaseList: TypeAlias = list[
    "capo_marketplace_catalog.types.listing_use_case.ListingUseCase"
]


# --- restJson1 ser/de ---
def serialize_json(value: UseCaseList) -> list:
    import capo_marketplace_catalog.types.listing_use_case

    out: list = []
    for item in value:
        out.append(capo_marketplace_catalog.types.listing_use_case.serialize_json(item))
    return out


def deserialize_json(data: list) -> UseCaseList:
    import capo_marketplace_catalog.types.listing_use_case

    out: UseCaseList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.listing_use_case.deserialize_json(item)
        )
    return out
