"""Generated from Smithy shape ``com.amazonaws.route53resolver#CreateResolverQueryLogConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_query_log_config


class CreateResolverQueryLogConfigResponse(TypedDict, closed=True):
    resolver_query_log_config: NotRequired[
        "capo_route53resolver.types.resolver_query_log_config.ResolverQueryLogConfig"
    ]
    """<p>Information about the <code>CreateResolverQueryLogConfig</code> request, including the status of the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateResolverQueryLogConfigResponse:
    out: CreateResolverQueryLogConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResolverQueryLogConfig") is not None:
        import capo_route53resolver.types.resolver_query_log_config

        out["resolver_query_log_config"] = (
            capo_route53resolver.types.resolver_query_log_config._deserialize_aws_json_1_1(
                data["ResolverQueryLogConfig"]
            )
        )
    return out
