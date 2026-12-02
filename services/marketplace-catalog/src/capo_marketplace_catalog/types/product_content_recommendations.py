"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ProductContentRecommendations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.citation_list
    import capo_marketplace_catalog.types.content_recommendation


class ProductContentRecommendations(TypedDict, closed=True):
    product_title: NotRequired[
        "capo_marketplace_catalog.types.content_recommendation.ContentRecommendation"
    ]
    """<p>The recommendation for the product title.</p>"""
    short_description: NotRequired[
        "capo_marketplace_catalog.types.content_recommendation.ContentRecommendation"
    ]
    """<p>The recommendation for the short description.</p>"""
    long_description: NotRequired[
        "capo_marketplace_catalog.types.content_recommendation.ContentRecommendation"
    ]
    """<p>The recommendation for the long description.</p>"""
    support_description: NotRequired[
        "capo_marketplace_catalog.types.content_recommendation.ContentRecommendation"
    ]
    """<p>The recommendation for the support description.</p>"""
    highlights: NotRequired[
        "capo_marketplace_catalog.types.content_recommendation.ContentRecommendation"
    ]
    """<p>The recommendation for the highlights.</p>"""
    search_keywords: NotRequired[
        "capo_marketplace_catalog.types.content_recommendation.ContentRecommendation"
    ]
    """<p>The recommendation for the search keywords.</p>"""
    categories: NotRequired[
        "capo_marketplace_catalog.types.content_recommendation.ContentRecommendation"
    ]
    """<p>The recommendation for the categories.</p>"""
    additional_resources: NotRequired[
        "capo_marketplace_catalog.types.content_recommendation.ContentRecommendation"
    ]
    """<p>The recommendation for the additional resources. Each alternative has up to 3 resources.</p>"""
    citations: "capo_marketplace_catalog.types.citation_list.CitationList"
    """<p>The sources that the recommendations are based on. You can have up to 5 sources. The list is empty if there are none.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ProductContentRecommendations) -> dict:
    out: dict = {}
    if "product_title" in value:
        import capo_marketplace_catalog.types.content_recommendation

        out["ProductTitle"] = (
            capo_marketplace_catalog.types.content_recommendation.serialize_json(
                value["product_title"]
            )
        )
    if "short_description" in value:
        import capo_marketplace_catalog.types.content_recommendation

        out["ShortDescription"] = (
            capo_marketplace_catalog.types.content_recommendation.serialize_json(
                value["short_description"]
            )
        )
    if "long_description" in value:
        import capo_marketplace_catalog.types.content_recommendation

        out["LongDescription"] = (
            capo_marketplace_catalog.types.content_recommendation.serialize_json(
                value["long_description"]
            )
        )
    if "support_description" in value:
        import capo_marketplace_catalog.types.content_recommendation

        out["SupportDescription"] = (
            capo_marketplace_catalog.types.content_recommendation.serialize_json(
                value["support_description"]
            )
        )
    if "highlights" in value:
        import capo_marketplace_catalog.types.content_recommendation

        out["Highlights"] = (
            capo_marketplace_catalog.types.content_recommendation.serialize_json(
                value["highlights"]
            )
        )
    if "search_keywords" in value:
        import capo_marketplace_catalog.types.content_recommendation

        out["SearchKeywords"] = (
            capo_marketplace_catalog.types.content_recommendation.serialize_json(
                value["search_keywords"]
            )
        )
    if "categories" in value:
        import capo_marketplace_catalog.types.content_recommendation

        out["Categories"] = (
            capo_marketplace_catalog.types.content_recommendation.serialize_json(
                value["categories"]
            )
        )
    if "additional_resources" in value:
        import capo_marketplace_catalog.types.content_recommendation

        out["AdditionalResources"] = (
            capo_marketplace_catalog.types.content_recommendation.serialize_json(
                value["additional_resources"]
            )
        )
    import capo_marketplace_catalog.types.citation_list

    out["Citations"] = capo_marketplace_catalog.types.citation_list.serialize_json(
        value["citations"]
    )
    return out


def deserialize_json(data: dict) -> ProductContentRecommendations:
    out: ProductContentRecommendations = {}  # type: ignore[typeddict-item]
    if data.get("ProductTitle") is not None:
        import capo_marketplace_catalog.types.content_recommendation

        out["product_title"] = (
            capo_marketplace_catalog.types.content_recommendation.deserialize_json(
                data["ProductTitle"]
            )
        )
    if data.get("ShortDescription") is not None:
        import capo_marketplace_catalog.types.content_recommendation

        out["short_description"] = (
            capo_marketplace_catalog.types.content_recommendation.deserialize_json(
                data["ShortDescription"]
            )
        )
    if data.get("LongDescription") is not None:
        import capo_marketplace_catalog.types.content_recommendation

        out["long_description"] = (
            capo_marketplace_catalog.types.content_recommendation.deserialize_json(
                data["LongDescription"]
            )
        )
    if data.get("SupportDescription") is not None:
        import capo_marketplace_catalog.types.content_recommendation

        out["support_description"] = (
            capo_marketplace_catalog.types.content_recommendation.deserialize_json(
                data["SupportDescription"]
            )
        )
    if data.get("Highlights") is not None:
        import capo_marketplace_catalog.types.content_recommendation

        out["highlights"] = (
            capo_marketplace_catalog.types.content_recommendation.deserialize_json(
                data["Highlights"]
            )
        )
    if data.get("SearchKeywords") is not None:
        import capo_marketplace_catalog.types.content_recommendation

        out["search_keywords"] = (
            capo_marketplace_catalog.types.content_recommendation.deserialize_json(
                data["SearchKeywords"]
            )
        )
    if data.get("Categories") is not None:
        import capo_marketplace_catalog.types.content_recommendation

        out["categories"] = (
            capo_marketplace_catalog.types.content_recommendation.deserialize_json(
                data["Categories"]
            )
        )
    if data.get("AdditionalResources") is not None:
        import capo_marketplace_catalog.types.content_recommendation

        out["additional_resources"] = (
            capo_marketplace_catalog.types.content_recommendation.deserialize_json(
                data["AdditionalResources"]
            )
        )
    if data.get("Citations") is not None:
        import capo_marketplace_catalog.types.citation_list

        out["citations"] = (
            capo_marketplace_catalog.types.citation_list.deserialize_json(
                data["Citations"]
            )
        )
    else:
        out["citations"] = []
    return out
