"""Generated from Smithy shape ``com.amazonaws.glue#ListDataQualityRulesetEvaluationRunsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_quality_ruleset_evaluation_run_list
    import capo_glue.types.pagination_token


class ListDataQualityRulesetEvaluationRunsResponse(TypedDict, closed=True):
    runs: NotRequired[
        "capo_glue.types.data_quality_ruleset_evaluation_run_list.DataQualityRulesetEvaluationRunList"
    ]
    """<p>A list of <code>DataQualityRulesetEvaluationRunDescription</code> objects representing data quality ruleset runs.</p>"""
    next_token: NotRequired["capo_glue.types.pagination_token.PaginationToken"]
    """<p>A pagination token, if more results are available.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListDataQualityRulesetEvaluationRunsResponse:
    out: ListDataQualityRulesetEvaluationRunsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Runs") is not None:
        import capo_glue.types.data_quality_ruleset_evaluation_run_list

        out["runs"] = (
            capo_glue.types.data_quality_ruleset_evaluation_run_list._deserialize_aws_json_1_1(
                data["Runs"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
