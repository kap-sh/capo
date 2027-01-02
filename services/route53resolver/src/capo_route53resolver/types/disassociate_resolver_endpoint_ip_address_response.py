"""Generated from Smithy shape ``com.amazonaws.route53resolver#DisassociateResolverEndpointIpAddressResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_endpoint


class DisassociateResolverEndpointIpAddressResponse(TypedDict, closed=True):
    resolver_endpoint: NotRequired[
        "capo_route53resolver.types.resolver_endpoint.ResolverEndpoint"
    ]
    """<p>The response to an <code>DisassociateResolverEndpointIpAddress</code> request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DisassociateResolverEndpointIpAddressResponse:
    out: DisassociateResolverEndpointIpAddressResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResolverEndpoint") is not None:
        import capo_route53resolver.types.resolver_endpoint

        out["resolver_endpoint"] = (
            capo_route53resolver.types.resolver_endpoint._deserialize_aws_json_1_1(
                data["ResolverEndpoint"]
            )
        )
    return out
