"""Generated from Smithy shape ``com.amazonaws.route53resolver#GetResolverQueryLogConfigPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_query_log_config_policy


class GetResolverQueryLogConfigPolicyResponse(TypedDict, closed=True):
    resolver_query_log_config_policy: NotRequired[
        "capo_route53resolver.types.resolver_query_log_config_policy.ResolverQueryLogConfigPolicy"
    ]
    """<p>Information about the query logging policy for the query logging configuration that you specified in a <code>GetResolverQueryLogConfigPolicy</code> request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetResolverQueryLogConfigPolicyResponse:
    out: GetResolverQueryLogConfigPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResolverQueryLogConfigPolicy") is not None:
        out["resolver_query_log_config_policy"] = data["ResolverQueryLogConfigPolicy"]
    return out
