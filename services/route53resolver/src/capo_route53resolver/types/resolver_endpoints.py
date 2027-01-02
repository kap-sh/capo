"""Generated from Smithy shape ``com.amazonaws.route53resolver#ResolverEndpoints``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_endpoint

ResolverEndpoints: TypeAlias = list[
    "capo_route53resolver.types.resolver_endpoint.ResolverEndpoint"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResolverEndpoints:
    import capo_route53resolver.types.resolver_endpoint

    out: ResolverEndpoints = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53resolver.types.resolver_endpoint._deserialize_aws_json_1_1(item)
        )
    return out
