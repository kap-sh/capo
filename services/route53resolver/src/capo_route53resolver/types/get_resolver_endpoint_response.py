"""Generated from Smithy shape ``com.amazonaws.route53resolver#GetResolverEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_endpoint


class GetResolverEndpointResponse(TypedDict, closed=True):
    resolver_endpoint: NotRequired[
        "capo_route53resolver.types.resolver_endpoint.ResolverEndpoint"
    ]
    """<p>Information about the Resolver endpoint that you specified in a <code>GetResolverEndpoint</code> request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetResolverEndpointResponse:
    out: GetResolverEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResolverEndpoint") is not None:
        import capo_route53resolver.types.resolver_endpoint

        out["resolver_endpoint"] = (
            capo_route53resolver.types.resolver_endpoint._deserialize_aws_json_1_1(
                data["ResolverEndpoint"]
            )
        )
    return out
