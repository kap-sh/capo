"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeConfigurationAggregatorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.configuration_aggregator_list
    import capo_config_service.types.string


class DescribeConfigurationAggregatorsResponse(TypedDict, closed=True):
    configuration_aggregators: NotRequired[
        "capo_config_service.types.configuration_aggregator_list.ConfigurationAggregatorList"
    ]
    """<p>Returns a ConfigurationAggregators object.</p>"""
    next_token: NotRequired["capo_config_service.types.string.String"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeConfigurationAggregatorsResponse:
    out: DescribeConfigurationAggregatorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationAggregators") is not None:
        import capo_config_service.types.configuration_aggregator_list

        out["configuration_aggregators"] = (
            capo_config_service.types.configuration_aggregator_list._deserialize_aws_json_1_1(
                data["ConfigurationAggregators"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
