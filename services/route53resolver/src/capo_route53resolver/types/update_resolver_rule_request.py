"""Generated from Smithy shape ``com.amazonaws.route53resolver#UpdateResolverRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_rule_config
    import capo_route53resolver.types.resource_id


class UpdateResolverRuleRequest(TypedDict, closed=True):
    resolver_rule_id: "capo_route53resolver.types.resource_id.ResourceId"
    """<p>The ID of the Resolver rule that you want to update.</p>"""
    config: "capo_route53resolver.types.resolver_rule_config.ResolverRuleConfig"
    """<p>The new settings for the Resolver rule.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateResolverRuleRequest) -> dict:
    out: dict = {}
    out["ResolverRuleId"] = value["resolver_rule_id"]
    import capo_route53resolver.types.resolver_rule_config

    out["Config"] = (
        capo_route53resolver.types.resolver_rule_config._serialize_aws_json_1_1(
            value["config"]
        )
    )
    return out
