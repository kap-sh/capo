"""Generated from Smithy shape ``com.amazonaws.emr#ScalingRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.scaling_rule

ScalingRuleList: TypeAlias = list["capo_emr.types.scaling_rule.ScalingRule"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ScalingRuleList) -> list:
    import capo_emr.types.scaling_rule

    out: list = []
    for item in value:
        out.append(capo_emr.types.scaling_rule._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ScalingRuleList:
    import capo_emr.types.scaling_rule

    out: ScalingRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr.types.scaling_rule._deserialize_aws_json_1_1(item))
    return out
