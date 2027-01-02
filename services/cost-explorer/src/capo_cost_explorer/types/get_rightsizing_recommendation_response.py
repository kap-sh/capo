"""Generated from Smithy shape ``com.amazonaws.costexplorer#GetRightsizingRecommendationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.next_page_token
    import capo_cost_explorer.types.rightsizing_recommendation_configuration
    import capo_cost_explorer.types.rightsizing_recommendation_list
    import capo_cost_explorer.types.rightsizing_recommendation_metadata
    import capo_cost_explorer.types.rightsizing_recommendation_summary


class GetRightsizingRecommendationResponse(TypedDict, closed=True):
    metadata: NotRequired[
        "capo_cost_explorer.types.rightsizing_recommendation_metadata.RightsizingRecommendationMetadata"
    ]
    """<p>Information regarding this specific recommendation set.</p>"""
    summary: NotRequired[
        "capo_cost_explorer.types.rightsizing_recommendation_summary.RightsizingRecommendationSummary"
    ]
    """<p>Summary of this recommendation set.</p>"""
    rightsizing_recommendations: NotRequired[
        "capo_cost_explorer.types.rightsizing_recommendation_list.RightsizingRecommendationList"
    ]
    """<p>Recommendations to rightsize resources.</p>"""
    next_page_token: NotRequired[
        "capo_cost_explorer.types.next_page_token.NextPageToken"
    ]
    """<p>The token to retrieve the next set of results.</p>"""
    configuration: NotRequired[
        "capo_cost_explorer.types.rightsizing_recommendation_configuration.RightsizingRecommendationConfiguration"
    ]
    """<p>You can use Configuration to customize recommendations across two attributes. You can choose to view recommendations for instances within the same instance families or across different instance families. You can also choose to view your estimated savings that are associated with recommendations with consideration of existing Savings Plans or RI benefits, or neither. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRightsizingRecommendationResponse:
    out: GetRightsizingRecommendationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Metadata") is not None:
        import capo_cost_explorer.types.rightsizing_recommendation_metadata

        out["metadata"] = (
            capo_cost_explorer.types.rightsizing_recommendation_metadata._deserialize_aws_json_1_1(
                data["Metadata"]
            )
        )
    if data.get("Summary") is not None:
        import capo_cost_explorer.types.rightsizing_recommendation_summary

        out["summary"] = (
            capo_cost_explorer.types.rightsizing_recommendation_summary._deserialize_aws_json_1_1(
                data["Summary"]
            )
        )
    if data.get("RightsizingRecommendations") is not None:
        import capo_cost_explorer.types.rightsizing_recommendation_list

        out["rightsizing_recommendations"] = (
            capo_cost_explorer.types.rightsizing_recommendation_list._deserialize_aws_json_1_1(
                data["RightsizingRecommendations"]
            )
        )
    if data.get("NextPageToken") is not None:
        out["next_page_token"] = data["NextPageToken"]
    if data.get("Configuration") is not None:
        import capo_cost_explorer.types.rightsizing_recommendation_configuration

        out["configuration"] = (
            capo_cost_explorer.types.rightsizing_recommendation_configuration._deserialize_aws_json_1_1(
                data["Configuration"]
            )
        )
    return out
