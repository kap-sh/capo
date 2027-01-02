"""Generated from Smithy shape ``com.amazonaws.configservice#GetAggregateConfigRuleComplianceSummaryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.aggregate_compliance_count_list
    import capo_config_service.types.next_token
    import capo_config_service.types.string_with_char_limit256


class GetAggregateConfigRuleComplianceSummaryResponse(TypedDict, closed=True):
    group_by_key: NotRequired[
        "capo_config_service.types.string_with_char_limit256.StringWithCharLimit256"
    ]
    """<p>Groups the result based on ACCOUNT_ID or AWS_REGION.</p>"""
    aggregate_compliance_counts: NotRequired[
        "capo_config_service.types.aggregate_compliance_count_list.AggregateComplianceCountList"
    ]
    """<p>Returns a list of AggregateComplianceCounts object.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> GetAggregateConfigRuleComplianceSummaryResponse:
    out: GetAggregateConfigRuleComplianceSummaryResponse = {}  # type: ignore[typeddict-item]
    if data.get("GroupByKey") is not None:
        out["group_by_key"] = data["GroupByKey"]
    if data.get("AggregateComplianceCounts") is not None:
        import capo_config_service.types.aggregate_compliance_count_list

        out["aggregate_compliance_counts"] = (
            capo_config_service.types.aggregate_compliance_count_list._deserialize_aws_json_1_1(
                data["AggregateComplianceCounts"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
