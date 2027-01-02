"""Generated from Smithy shape ``com.amazonaws.sagemaker#CfnStackCreateParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.cfn_stack_create_parameter

CfnStackCreateParameters: TypeAlias = list[
    "capo_sagemaker.types.cfn_stack_create_parameter.CfnStackCreateParameter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CfnStackCreateParameters) -> list:
    import capo_sagemaker.types.cfn_stack_create_parameter

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.cfn_stack_create_parameter._serialize_aws_json_1_1(
                item
            )
        )
    return out
