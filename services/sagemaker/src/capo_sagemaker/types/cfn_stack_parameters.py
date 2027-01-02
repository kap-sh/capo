"""Generated from Smithy shape ``com.amazonaws.sagemaker#CfnStackParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.cfn_stack_parameter

CfnStackParameters: TypeAlias = list[
    "capo_sagemaker.types.cfn_stack_parameter.CfnStackParameter"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CfnStackParameters:
    import capo_sagemaker.types.cfn_stack_parameter

    out: CfnStackParameters = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.cfn_stack_parameter._deserialize_aws_json_1_1(item)
        )
    return out
