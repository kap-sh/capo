"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#CaseStudiesAlternativeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.case_studies_alternative

CaseStudiesAlternativeList: TypeAlias = list[
    "capo_marketplace_catalog.types.case_studies_alternative.CaseStudiesAlternative"
]


# --- restJson1 ser/de ---
def serialize_json(value: CaseStudiesAlternativeList) -> list:
    import capo_marketplace_catalog.types.case_studies_alternative

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_catalog.types.case_studies_alternative.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> CaseStudiesAlternativeList:
    import capo_marketplace_catalog.types.case_studies_alternative

    out: CaseStudiesAlternativeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.case_studies_alternative.deserialize_json(
                item
            )
        )
    return out
