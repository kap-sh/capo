"""Generated from Smithy shape ``com.amazonaws.apprunner#ListVpcIngressConnectionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apprunner.types.list_vpc_ingress_connections_filter
    import capo_apprunner.types.max_results
    import capo_apprunner.types.next_token


class ListVpcIngressConnectionsRequest(TypedDict, closed=True):
    filter: NotRequired[
        "capo_apprunner.types.list_vpc_ingress_connections_filter.ListVpcIngressConnectionsFilter"
    ]
    """<p>The VPC Ingress Connections to be listed based on either the Service Arn or Vpc Endpoint Id, or both.</p>"""
    max_results: NotRequired["capo_apprunner.types.max_results.MaxResults"]
    """<p>The maximum number of results to include in each response (result page). It's used for a paginated request.</p> <p>If you don't specify <code>MaxResults</code>, the request retrieves all available results in a single response.</p>"""
    next_token: NotRequired["capo_apprunner.types.next_token.NextToken"]
    """<p>A token from a previous result page. It's used for a paginated request. The request retrieves the next result page. All other parameter values must be identical to the ones that are specified in the initial request.</p> <p>If you don't specify <code>NextToken</code>, the request retrieves the first result page.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListVpcIngressConnectionsRequest) -> dict:
    out: dict = {}
    if "filter" in value:
        import capo_apprunner.types.list_vpc_ingress_connections_filter

        out["Filter"] = (
            capo_apprunner.types.list_vpc_ingress_connections_filter._serialize_aws_json_1_0(
                value["filter"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
