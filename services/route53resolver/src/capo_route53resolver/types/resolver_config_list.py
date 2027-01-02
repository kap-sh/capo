"""Generated from Smithy shape ``com.amazonaws.route53resolver#ResolverConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_config

ResolverConfigList: TypeAlias = list[
    "capo_route53resolver.types.resolver_config.ResolverConfig"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResolverConfigList:
    import capo_route53resolver.types.resolver_config

    out: ResolverConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53resolver.types.resolver_config._deserialize_aws_json_1_1(item)
        )
    return out
