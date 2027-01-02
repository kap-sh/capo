"""Generated from Smithy shape ``com.amazonaws.wafv2#ExcludedRules``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.excluded_rule

ExcludedRules: TypeAlias = list["capo_wafv2.types.excluded_rule.ExcludedRule"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExcludedRules) -> list:
    import capo_wafv2.types.excluded_rule

    out: list = []
    for item in value:
        out.append(capo_wafv2.types.excluded_rule._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ExcludedRules:
    import capo_wafv2.types.excluded_rule

    out: ExcludedRules = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.excluded_rule._deserialize_aws_json_1_1(item))
    return out
