"""Generated from Smithy shape ``com.amazonaws.configservice#GetAggregateComplianceDetailsByConfigRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.aggregate_evaluation_result_list
    import capo_config_service.types.next_token


class GetAggregateComplianceDetailsByConfigRuleResponse(TypedDict, closed=True):
    aggregate_evaluation_results: NotRequired[
        "capo_config_service.types.aggregate_evaluation_result_list.AggregateEvaluationResultList"
    ]
    """<p>Returns an AggregateEvaluationResults object.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> GetAggregateComplianceDetailsByConfigRuleResponse:
    out: GetAggregateComplianceDetailsByConfigRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("AggregateEvaluationResults") is not None:
        import capo_config_service.types.aggregate_evaluation_result_list

        out["aggregate_evaluation_results"] = (
            capo_config_service.types.aggregate_evaluation_result_list._deserialize_aws_json_1_1(
                data["AggregateEvaluationResults"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
