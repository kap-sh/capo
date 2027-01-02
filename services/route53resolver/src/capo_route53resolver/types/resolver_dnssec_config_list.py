"""Generated from Smithy shape ``com.amazonaws.route53resolver#ResolverDnssecConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_dnssec_config

ResolverDnssecConfigList: TypeAlias = list[
    "capo_route53resolver.types.resolver_dnssec_config.ResolverDnssecConfig"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResolverDnssecConfigList:
    import capo_route53resolver.types.resolver_dnssec_config

    out: ResolverDnssecConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53resolver.types.resolver_dnssec_config._deserialize_aws_json_1_1(
                item
            )
        )
    return out
