"""Generated from Smithy shape ``com.amazonaws.ssm#ParameterPolicyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.parameter_inline_policy

ParameterPolicyList: TypeAlias = list[
    "capo_ssm.types.parameter_inline_policy.ParameterInlinePolicy"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ParameterPolicyList:
    import capo_ssm.types.parameter_inline_policy

    out: ParameterPolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.parameter_inline_policy._deserialize_aws_json_1_1(item)
        )
    return out
