"""Generated from Smithy shape ``com.amazonaws.configservice#GetAggregateConformancePackComplianceSummaryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.aggregate_conformance_pack_compliance_summary_filters
    import capo_config_service.types.aggregate_conformance_pack_compliance_summary_group_key
    import capo_config_service.types.configuration_aggregator_name
    import capo_config_service.types.limit
    import capo_config_service.types.next_token


class GetAggregateConformancePackComplianceSummaryRequest(TypedDict, closed=True):
    configuration_aggregator_name: "capo_config_service.types.configuration_aggregator_name.ConfigurationAggregatorName"
    """<p>The name of the configuration aggregator.</p>"""
    filters: NotRequired[
        "capo_config_service.types.aggregate_conformance_pack_compliance_summary_filters.AggregateConformancePackComplianceSummaryFilters"
    ]
    """<p>Filters the results based on the <code>AggregateConformancePackComplianceSummaryFilters</code> object.</p>"""
    group_by_key: NotRequired[
        "capo_config_service.types.aggregate_conformance_pack_compliance_summary_group_key.AggregateConformancePackComplianceSummaryGroupKey"
    ]
    """<p>Groups the result based on Amazon Web Services account ID or Amazon Web Services Region.</p>"""
    limit: NotRequired["capo_config_service.types.limit.Limit"]
    """<p>The maximum number of results returned on each page. The default is maximum. If you specify 0, Config uses the default.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: GetAggregateConformancePackComplianceSummaryRequest,
) -> dict:
    out: dict = {}
    out["ConfigurationAggregatorName"] = value["configuration_aggregator_name"]
    if "filters" in value:
        import capo_config_service.types.aggregate_conformance_pack_compliance_summary_filters

        out["Filters"] = (
            capo_config_service.types.aggregate_conformance_pack_compliance_summary_filters._serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "group_by_key" in value:
        import capo_config_service.types.aggregate_conformance_pack_compliance_summary_group_key

        out["GroupByKey"] = (
            capo_config_service.types.aggregate_conformance_pack_compliance_summary_group_key._serialize_aws_json_1_1(
                value["group_by_key"]
            )
        )
    if "limit" in value:
        out["Limit"] = value["limit"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
