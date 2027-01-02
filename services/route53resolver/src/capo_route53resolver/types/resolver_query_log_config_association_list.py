"""Generated from Smithy shape ``com.amazonaws.route53resolver#ResolverQueryLogConfigAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_query_log_config_association

ResolverQueryLogConfigAssociationList: TypeAlias = list[
    "capo_route53resolver.types.resolver_query_log_config_association.ResolverQueryLogConfigAssociation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResolverQueryLogConfigAssociationList:
    import capo_route53resolver.types.resolver_query_log_config_association

    out: ResolverQueryLogConfigAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53resolver.types.resolver_query_log_config_association._deserialize_aws_json_1_1(
                item
            )
        )
    return out
