"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#CaseStudyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.listing_case_study

CaseStudyList: TypeAlias = list[
    "capo_marketplace_catalog.types.listing_case_study.ListingCaseStudy"
]


# --- restJson1 ser/de ---
def serialize_json(value: CaseStudyList) -> list:
    import capo_marketplace_catalog.types.listing_case_study

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_catalog.types.listing_case_study.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> CaseStudyList:
    import capo_marketplace_catalog.types.listing_case_study

    out: CaseStudyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.listing_case_study.deserialize_json(item)
        )
    return out
