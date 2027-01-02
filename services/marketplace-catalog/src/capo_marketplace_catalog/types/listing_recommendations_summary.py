"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ListingRecommendationsSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.entity_revision
    import capo_marketplace_catalog.types.listing_quality_tier


class ListingRecommendationsSummary(TypedDict, closed=True):
    tier: "capo_marketplace_catalog.types.listing_quality_tier.ListingQualityTier"
    """<p>The quality tier of the listing. Valid values are <code>NEEDS_IMPROVEMENT</code>, <code>BASIC</code>, <code>STRONG</code>, and <code>EXCELLENT</code>.</p>"""
    entity_revision: NotRequired[
        "capo_marketplace_catalog.types.entity_revision.EntityRevision"
    ]
    """<p>The revision of the entity that the recommendations were generated against. To check whether the recommendations are out of date, compare this value with the current revision of the entity.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListingRecommendationsSummary:
    out: ListingRecommendationsSummary = {}  # type: ignore[typeddict-item]
    if data.get("Tier") is not None:
        import capo_marketplace_catalog.types.listing_quality_tier

        out["tier"] = (
            capo_marketplace_catalog.types.listing_quality_tier._deserialize_json(
                data["Tier"]
            )
        )
    else:
        import typing

        out["tier"] = typing.cast(
            "capo_marketplace_catalog.types.listing_quality_tier.ListingQualityTier", ""
        )
    if data.get("EntityRevision") is not None:
        out["entity_revision"] = data["EntityRevision"]
    return out
