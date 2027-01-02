"""Generated from Smithy shape ``com.amazonaws.route53resolver#ListResolverEndpointsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.max_results
    import capo_route53resolver.types.next_token
    import capo_route53resolver.types.resolver_endpoints


class ListResolverEndpointsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_route53resolver.types.next_token.NextToken"]
    """<p>If more than <code>MaxResults</code> IP addresses match the specified criteria, you can submit another <code>ListResolverEndpoint</code> request to get the next group of results. In the next request, specify the value of <code>NextToken</code> from the previous response. </p>"""
    max_results: NotRequired["capo_route53resolver.types.max_results.MaxResults"]
    """<p>The value that you specified for <code>MaxResults</code> in the request.</p>"""
    resolver_endpoints: NotRequired[
        "capo_route53resolver.types.resolver_endpoints.ResolverEndpoints"
    ]
    """<p>The Resolver endpoints that were created by using the current Amazon Web Services account, and that match the specified filters, if any.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListResolverEndpointsResponse:
    out: ListResolverEndpointsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("ResolverEndpoints") is not None:
        import capo_route53resolver.types.resolver_endpoints

        out["resolver_endpoints"] = (
            capo_route53resolver.types.resolver_endpoints._deserialize_aws_json_1_1(
                data["ResolverEndpoints"]
            )
        )
    return out
