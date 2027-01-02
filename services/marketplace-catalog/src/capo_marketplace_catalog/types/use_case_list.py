"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#UseCaseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.listing_use_case

UseCaseList: TypeAlias = list[
    "capo_marketplace_catalog.types.listing_use_case.ListingUseCase"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UseCaseList:
    import capo_marketplace_catalog.types.listing_use_case

    out: UseCaseList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.listing_use_case._deserialize_json(item)
        )
    return out
