"""Generated from Smithy shape ``com.amazonaws.configservice#ConfigurationAggregator``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.account_aggregation_source_list
    import capo_config_service.types.aggregator_filters
    import capo_config_service.types.configuration_aggregator_arn
    import capo_config_service.types.configuration_aggregator_name
    import capo_config_service.types.date
    import capo_config_service.types.organization_aggregation_source
    import capo_config_service.types.string_with_char_limit256


class ConfigurationAggregator(TypedDict, closed=True):
    configuration_aggregator_name: NotRequired[
        "capo_config_service.types.configuration_aggregator_name.ConfigurationAggregatorName"
    ]
    """<p>The name of the aggregator.</p>"""
    configuration_aggregator_arn: NotRequired[
        "capo_config_service.types.configuration_aggregator_arn.ConfigurationAggregatorArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the aggregator.</p>"""
    account_aggregation_sources: NotRequired[
        "capo_config_service.types.account_aggregation_source_list.AccountAggregationSourceList"
    ]
    """<p>Provides a list of source accounts and regions to be aggregated.</p>"""
    organization_aggregation_source: NotRequired[
        "capo_config_service.types.organization_aggregation_source.OrganizationAggregationSource"
    ]
    """<p>Provides an organization and list of regions to be aggregated.</p>"""
    creation_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time stamp when the configuration aggregator was created.</p>"""
    last_updated_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time of the last update.</p>"""
    created_by: NotRequired[
        "capo_config_service.types.string_with_char_limit256.StringWithCharLimit256"
    ]
    """<p>Amazon Web Services service that created the configuration aggregator.</p>"""
    aggregator_filters: NotRequired[
        "capo_config_service.types.aggregator_filters.AggregatorFilters"
    ]
    """<p>An object to filter the data you specify for an aggregator.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ConfigurationAggregator:
    out: ConfigurationAggregator = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationAggregatorName") is not None:
        out["configuration_aggregator_name"] = data["ConfigurationAggregatorName"]
    if data.get("ConfigurationAggregatorArn") is not None:
        out["configuration_aggregator_arn"] = data["ConfigurationAggregatorArn"]
    if data.get("AccountAggregationSources") is not None:
        import capo_config_service.types.account_aggregation_source_list

        out["account_aggregation_sources"] = (
            capo_config_service.types.account_aggregation_source_list._deserialize_aws_json_1_1(
                data["AccountAggregationSources"]
            )
        )
    if data.get("OrganizationAggregationSource") is not None:
        import capo_config_service.types.organization_aggregation_source

        out["organization_aggregation_source"] = (
            capo_config_service.types.organization_aggregation_source._deserialize_aws_json_1_1(
                data["OrganizationAggregationSource"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_config_service.types.date

        out["creation_time"] = capo_config_service.types.date._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_config_service.types.date

        out["last_updated_time"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["LastUpdatedTime"]
            )
        )
    if data.get("CreatedBy") is not None:
        out["created_by"] = data["CreatedBy"]
    if data.get("AggregatorFilters") is not None:
        import capo_config_service.types.aggregator_filters

        out["aggregator_filters"] = (
            capo_config_service.types.aggregator_filters._deserialize_aws_json_1_1(
                data["AggregatorFilters"]
            )
        )
    return out
