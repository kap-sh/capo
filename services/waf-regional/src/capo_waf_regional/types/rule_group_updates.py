"""Generated from Smithy shape ``com.amazonaws.wafregional#RuleGroupUpdates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.rule_group_update

RuleGroupUpdates: TypeAlias = list[
    "capo_waf_regional.types.rule_group_update.RuleGroupUpdate"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RuleGroupUpdates) -> list:
    import capo_waf_regional.types.rule_group_update

    out: list = []
    for item in value:
        out.append(
            capo_waf_regional.types.rule_group_update._serialize_aws_json_1_1(item)
        )
    return out
