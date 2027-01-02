"""Generated from Smithy shape ``com.amazonaws.route53resolver#DeleteResolverRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_rule


class DeleteResolverRuleResponse(TypedDict, closed=True):
    resolver_rule: NotRequired["capo_route53resolver.types.resolver_rule.ResolverRule"]
    """<p>Information about the <code>DeleteResolverRule</code> request, including the status of the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteResolverRuleResponse:
    out: DeleteResolverRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResolverRule") is not None:
        import capo_route53resolver.types.resolver_rule

        out["resolver_rule"] = (
            capo_route53resolver.types.resolver_rule._deserialize_aws_json_1_1(
                data["ResolverRule"]
            )
        )
    return out
