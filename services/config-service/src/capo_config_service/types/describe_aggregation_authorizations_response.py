"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeAggregationAuthorizationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.aggregation_authorization_list
    import capo_config_service.types.string


class DescribeAggregationAuthorizationsResponse(TypedDict, closed=True):
    aggregation_authorizations: NotRequired[
        "capo_config_service.types.aggregation_authorization_list.AggregationAuthorizationList"
    ]
    """<p>Returns a list of authorizations granted to various aggregator accounts and regions.</p>"""
    next_token: NotRequired["capo_config_service.types.string.String"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAggregationAuthorizationsResponse:
    out: DescribeAggregationAuthorizationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AggregationAuthorizations") is not None:
        import capo_config_service.types.aggregation_authorization_list

        out["aggregation_authorizations"] = (
            capo_config_service.types.aggregation_authorization_list._deserialize_aws_json_1_1(
                data["AggregationAuthorizations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
