"""Generated from Smithy shape ``com.amazonaws.glue#ListDataQualityRuleRecommendationRunsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_quality_rule_recommendation_run_list
    import capo_glue.types.pagination_token


class ListDataQualityRuleRecommendationRunsResponse(TypedDict, closed=True):
    runs: NotRequired[
        "capo_glue.types.data_quality_rule_recommendation_run_list.DataQualityRuleRecommendationRunList"
    ]
    """<p>A list of <code>DataQualityRuleRecommendationRunDescription</code> objects.</p>"""
    next_token: NotRequired["capo_glue.types.pagination_token.PaginationToken"]
    """<p>A pagination token, if more results are available.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListDataQualityRuleRecommendationRunsResponse:
    out: ListDataQualityRuleRecommendationRunsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Runs") is not None:
        import capo_glue.types.data_quality_rule_recommendation_run_list

        out["runs"] = (
            capo_glue.types.data_quality_rule_recommendation_run_list._deserialize_aws_json_1_1(
                data["Runs"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
