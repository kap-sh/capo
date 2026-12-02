"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#SolutionContentRecommendations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.citation_list
    import capo_marketplace_catalog.types.content_recommendation


class SolutionContentRecommendations(TypedDict, closed=True):
    title: NotRequired[
        "capo_marketplace_catalog.types.content_recommendation.ContentRecommendation"
    ]
    """<p>The recommendation for the external title of the solution.</p>"""
    short_description: NotRequired[
        "capo_marketplace_catalog.types.content_recommendation.ContentRecommendation"
    ]
    """<p>The recommendation for the value proposition of the solution.</p>"""
    long_description: NotRequired[
        "capo_marketplace_catalog.types.content_recommendation.ContentRecommendation"
    ]
    """<p>The recommendation for the long description of the solution.</p>"""
    integration_details: NotRequired[
        "capo_marketplace_catalog.types.content_recommendation.ContentRecommendation"
    ]
    """<p>The recommendation for the integration details of the solution.</p>"""
    additional_resources: NotRequired[
        "capo_marketplace_catalog.types.content_recommendation.ContentRecommendation"
    ]
    """<p>The recommendation for the additional resources. Each alternative has up to 8 resources.</p>"""
    use_cases: NotRequired[
        "capo_marketplace_catalog.types.content_recommendation.ContentRecommendation"
    ]
    """<p>The recommendation for the use cases of the solution.</p>"""
    case_studies: NotRequired[
        "capo_marketplace_catalog.types.content_recommendation.ContentRecommendation"
    ]
    """<p>The recommendation for the case studies of the solution. Each alternative has up to 20 case studies.</p>"""
    citations: "capo_marketplace_catalog.types.citation_list.CitationList"
    """<p>The sources that the recommendations are based on. You can have up to 5 sources. The list is empty if there are none.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SolutionContentRecommendations) -> dict:
    out: dict = {}
    if "title" in value:
        import capo_marketplace_catalog.types.content_recommendation

        out["Title"] = (
            capo_marketplace_catalog.types.content_recommendation.serialize_json(
                value["title"]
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
    if "integration_details" in value:
        import capo_marketplace_catalog.types.content_recommendation

        out["IntegrationDetails"] = (
            capo_marketplace_catalog.types.content_recommendation.serialize_json(
                value["integration_details"]
            )
        )
    if "additional_resources" in value:
        import capo_marketplace_catalog.types.content_recommendation

        out["AdditionalResources"] = (
            capo_marketplace_catalog.types.content_recommendation.serialize_json(
                value["additional_resources"]
            )
        )
    if "use_cases" in value:
        import capo_marketplace_catalog.types.content_recommendation

        out["UseCases"] = (
            capo_marketplace_catalog.types.content_recommendation.serialize_json(
                value["use_cases"]
            )
        )
    if "case_studies" in value:
        import capo_marketplace_catalog.types.content_recommendation

        out["CaseStudies"] = (
            capo_marketplace_catalog.types.content_recommendation.serialize_json(
                value["case_studies"]
            )
        )
    import capo_marketplace_catalog.types.citation_list

    out["Citations"] = capo_marketplace_catalog.types.citation_list.serialize_json(
        value["citations"]
    )
    return out


def deserialize_json(data: dict) -> SolutionContentRecommendations:
    out: SolutionContentRecommendations = {}  # type: ignore[typeddict-item]
    if data.get("Title") is not None:
        import capo_marketplace_catalog.types.content_recommendation

        out["title"] = (
            capo_marketplace_catalog.types.content_recommendation.deserialize_json(
                data["Title"]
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
    if data.get("IntegrationDetails") is not None:
        import capo_marketplace_catalog.types.content_recommendation

        out["integration_details"] = (
            capo_marketplace_catalog.types.content_recommendation.deserialize_json(
                data["IntegrationDetails"]
            )
        )
    if data.get("AdditionalResources") is not None:
        import capo_marketplace_catalog.types.content_recommendation

        out["additional_resources"] = (
            capo_marketplace_catalog.types.content_recommendation.deserialize_json(
                data["AdditionalResources"]
            )
        )
    if data.get("UseCases") is not None:
        import capo_marketplace_catalog.types.content_recommendation

        out["use_cases"] = (
            capo_marketplace_catalog.types.content_recommendation.deserialize_json(
                data["UseCases"]
            )
        )
    if data.get("CaseStudies") is not None:
        import capo_marketplace_catalog.types.content_recommendation

        out["case_studies"] = (
            capo_marketplace_catalog.types.content_recommendation.deserialize_json(
                data["CaseStudies"]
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
