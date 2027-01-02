"""Generated from Smithy shape ``com.amazonaws.route53resolver#ResolverRuleAssociations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_rule_association

ResolverRuleAssociations: TypeAlias = list[
    "capo_route53resolver.types.resolver_rule_association.ResolverRuleAssociation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResolverRuleAssociations:
    import capo_route53resolver.types.resolver_rule_association

    out: ResolverRuleAssociations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53resolver.types.resolver_rule_association._deserialize_aws_json_1_1(
                item
            )
        )
    return out
