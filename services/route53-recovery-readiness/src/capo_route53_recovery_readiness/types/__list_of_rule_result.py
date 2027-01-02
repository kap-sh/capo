"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#__listOfRuleResult``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.rule_result

__listOfRuleResult: TypeAlias = list[
    "capo_route53_recovery_readiness.types.rule_result.RuleResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfRuleResult:
    import capo_route53_recovery_readiness.types.rule_result

    out: __listOfRuleResult = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53_recovery_readiness.types.rule_result._deserialize_json(item)
        )
    return out
