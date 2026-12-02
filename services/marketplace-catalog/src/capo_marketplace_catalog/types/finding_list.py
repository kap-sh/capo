"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#FindingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.listing_finding

FindingList: TypeAlias = list[
    "capo_marketplace_catalog.types.listing_finding.ListingFinding"
]


# --- restJson1 ser/de ---
def serialize_json(value: FindingList) -> list:
    import capo_marketplace_catalog.types.listing_finding

    out: list = []
    for item in value:
        out.append(capo_marketplace_catalog.types.listing_finding.serialize_json(item))
    return out


def deserialize_json(data: list) -> FindingList:
    import capo_marketplace_catalog.types.listing_finding

    out: FindingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.listing_finding.deserialize_json(item)
        )
    return out
