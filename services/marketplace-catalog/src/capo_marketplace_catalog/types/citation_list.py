"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#CitationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.recommendation_citation

CitationList: TypeAlias = list[
    "capo_marketplace_catalog.types.recommendation_citation.RecommendationCitation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CitationList:
    import capo_marketplace_catalog.types.recommendation_citation

    out: CitationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.recommendation_citation._deserialize_json(
                item
            )
        )
    return out
