"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#CaseStudyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.listing_case_study

CaseStudyList: TypeAlias = list[
    "capo_marketplace_catalog.types.listing_case_study.ListingCaseStudy"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CaseStudyList:
    import capo_marketplace_catalog.types.listing_case_study

    out: CaseStudyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.listing_case_study._deserialize_json(item)
        )
    return out
