"""Generated from Smithy shape ``com.amazonaws.route53resolver#GetResolverConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_config


class GetResolverConfigResponse(TypedDict, closed=True):
    resolver_config: NotRequired[
        "capo_route53resolver.types.resolver_config.ResolverConfig"
    ]
    """<p>Information about the behavior configuration of Route 53 Resolver behavior for the VPC you specified in the <code>GetResolverConfig</code> request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetResolverConfigResponse:
    out: GetResolverConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResolverConfig") is not None:
        import capo_route53resolver.types.resolver_config

        out["resolver_config"] = (
            capo_route53resolver.types.resolver_config._deserialize_aws_json_1_1(
                data["ResolverConfig"]
            )
        )
    return out
