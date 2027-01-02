"""Generated from Smithy shape ``com.amazonaws.route53resolver#ResolverQueryLogConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_query_log_config

ResolverQueryLogConfigList: TypeAlias = list[
    "capo_route53resolver.types.resolver_query_log_config.ResolverQueryLogConfig"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResolverQueryLogConfigList:
    import capo_route53resolver.types.resolver_query_log_config

    out: ResolverQueryLogConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53resolver.types.resolver_query_log_config._deserialize_aws_json_1_1(
                item
            )
        )
    return out
