"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeConfigurationAggregatorSourcesStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.aggregated_source_status_list
    import capo_config_service.types.string


class DescribeConfigurationAggregatorSourcesStatusResponse(TypedDict, closed=True):
    aggregated_source_status_list: NotRequired[
        "capo_config_service.types.aggregated_source_status_list.AggregatedSourceStatusList"
    ]
    """<p>Returns an AggregatedSourceStatus object. </p>"""
    next_token: NotRequired["capo_config_service.types.string.String"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeConfigurationAggregatorSourcesStatusResponse:
    out: DescribeConfigurationAggregatorSourcesStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("AggregatedSourceStatusList") is not None:
        import capo_config_service.types.aggregated_source_status_list

        out["aggregated_source_status_list"] = (
            capo_config_service.types.aggregated_source_status_list._deserialize_aws_json_1_1(
                data["AggregatedSourceStatusList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
