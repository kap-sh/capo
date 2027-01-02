"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeAggregateComplianceByConfigRulesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.config_rule_compliance_filters
    import capo_config_service.types.configuration_aggregator_name
    import capo_config_service.types.group_by_api_limit
    import capo_config_service.types.next_token


class DescribeAggregateComplianceByConfigRulesRequest(TypedDict, closed=True):
    configuration_aggregator_name: "capo_config_service.types.configuration_aggregator_name.ConfigurationAggregatorName"
    """<p>The name of the configuration aggregator.</p>"""
    filters: NotRequired[
        "capo_config_service.types.config_rule_compliance_filters.ConfigRuleComplianceFilters"
    ]
    """<p>Filters the results by ConfigRuleComplianceFilters object. </p>"""
    limit: NotRequired["capo_config_service.types.group_by_api_limit.GroupByAPILimit"]
    """<p>The maximum number of evaluation results returned on each page. The default is maximum. If you specify 0, Config uses the default.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: DescribeAggregateComplianceByConfigRulesRequest,
) -> dict:
    out: dict = {}
    out["ConfigurationAggregatorName"] = value["configuration_aggregator_name"]
    if "filters" in value:
        import capo_config_service.types.config_rule_compliance_filters

        out["Filters"] = (
            capo_config_service.types.config_rule_compliance_filters._serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "limit" in value:
        out["Limit"] = value["limit"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
