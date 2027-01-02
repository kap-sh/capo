"""Generated from Smithy shape ``com.amazonaws.route53resolver#GetResolverQueryLogConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_query_log_config


class GetResolverQueryLogConfigResponse(TypedDict, closed=True):
    resolver_query_log_config: NotRequired[
        "capo_route53resolver.types.resolver_query_log_config.ResolverQueryLogConfig"
    ]
    """<p>Information about the Resolver query logging configuration that you specified in a <code>GetQueryLogConfig</code> request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetResolverQueryLogConfigResponse:
    out: GetResolverQueryLogConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResolverQueryLogConfig") is not None:
        import capo_route53resolver.types.resolver_query_log_config

        out["resolver_query_log_config"] = (
            capo_route53resolver.types.resolver_query_log_config._deserialize_aws_json_1_1(
                data["ResolverQueryLogConfig"]
            )
        )
    return out
