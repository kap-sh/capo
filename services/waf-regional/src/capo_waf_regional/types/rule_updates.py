"""Generated from Smithy shape ``com.amazonaws.wafregional#RuleUpdates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.rule_update

RuleUpdates: TypeAlias = list["capo_waf_regional.types.rule_update.RuleUpdate"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RuleUpdates) -> list:
    import capo_waf_regional.types.rule_update

    out: list = []
    for item in value:
        out.append(capo_waf_regional.types.rule_update._serialize_aws_json_1_1(item))
    return out
