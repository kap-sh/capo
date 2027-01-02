"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeAggregateComplianceByConfigRulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.aggregate_compliance_by_config_rule_list
    import capo_config_service.types.next_token


class DescribeAggregateComplianceByConfigRulesResponse(TypedDict, closed=True):
    aggregate_compliance_by_config_rules: NotRequired[
        "capo_config_service.types.aggregate_compliance_by_config_rule_list.AggregateComplianceByConfigRuleList"
    ]
    """<p>Returns a list of AggregateComplianceByConfigRule object.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeAggregateComplianceByConfigRulesResponse:
    out: DescribeAggregateComplianceByConfigRulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("AggregateComplianceByConfigRules") is not None:
        import capo_config_service.types.aggregate_compliance_by_config_rule_list

        out["aggregate_compliance_by_config_rules"] = (
            capo_config_service.types.aggregate_compliance_by_config_rule_list._deserialize_aws_json_1_1(
                data["AggregateComplianceByConfigRules"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
