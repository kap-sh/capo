"""Generated from Smithy shape ``com.amazonaws.route53resolver#GetResolverRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_rule


class GetResolverRuleResponse(TypedDict, closed=True):
    resolver_rule: NotRequired["capo_route53resolver.types.resolver_rule.ResolverRule"]
    """<p>Information about the Resolver rule that you specified in a <code>GetResolverRule</code> request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetResolverRuleResponse:
    out: GetResolverRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResolverRule") is not None:
        import capo_route53resolver.types.resolver_rule

        out["resolver_rule"] = (
            capo_route53resolver.types.resolver_rule._deserialize_aws_json_1_1(
                data["ResolverRule"]
            )
        )
    return out
