"""Generated from Smithy shape ``com.amazonaws.waf#ActivatedRules``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf.types.activated_rule

ActivatedRules: TypeAlias = list["capo_waf.types.activated_rule.ActivatedRule"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ActivatedRules:
    import capo_waf.types.activated_rule

    out: ActivatedRules = []
    for item in data:
        if item is None:
            continue
        out.append(capo_waf.types.activated_rule._deserialize_aws_json_1_1(item))
    return out
