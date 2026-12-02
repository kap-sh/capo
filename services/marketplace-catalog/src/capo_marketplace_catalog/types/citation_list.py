"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#CitationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.recommendation_citation

CitationList: TypeAlias = list[
    "capo_marketplace_catalog.types.recommendation_citation.RecommendationCitation"
]


# --- restJson1 ser/de ---
def serialize_json(value: CitationList) -> list:
    import capo_marketplace_catalog.types.recommendation_citation

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_catalog.types.recommendation_citation.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> CitationList:
    import capo_marketplace_catalog.types.recommendation_citation

    out: CitationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.recommendation_citation.deserialize_json(
                item
            )
        )
    return out
