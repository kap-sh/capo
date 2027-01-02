"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#__listOfListRulesOutput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.list_rules_output

__listOfListRulesOutput: TypeAlias = list[
    "capo_route53_recovery_readiness.types.list_rules_output.ListRulesOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfListRulesOutput:
    import capo_route53_recovery_readiness.types.list_rules_output

    out: __listOfListRulesOutput = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53_recovery_readiness.types.list_rules_output._deserialize_json(
                item
            )
        )
    return out
