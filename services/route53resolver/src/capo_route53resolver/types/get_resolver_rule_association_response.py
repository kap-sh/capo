"""Generated from Smithy shape ``com.amazonaws.route53resolver#GetResolverRuleAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_rule_association


class GetResolverRuleAssociationResponse(TypedDict, closed=True):
    resolver_rule_association: NotRequired[
        "capo_route53resolver.types.resolver_rule_association.ResolverRuleAssociation"
    ]
    """<p>Information about the Resolver rule association that you specified in a <code>GetResolverRuleAssociation</code> request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetResolverRuleAssociationResponse:
    out: GetResolverRuleAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResolverRuleAssociation") is not None:
        import capo_route53resolver.types.resolver_rule_association

        out["resolver_rule_association"] = (
            capo_route53resolver.types.resolver_rule_association._deserialize_aws_json_1_1(
                data["ResolverRuleAssociation"]
            )
        )
    return out
