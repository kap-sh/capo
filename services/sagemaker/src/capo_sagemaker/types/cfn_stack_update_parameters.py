"""Generated from Smithy shape ``com.amazonaws.sagemaker#CfnStackUpdateParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.cfn_stack_update_parameter

CfnStackUpdateParameters: TypeAlias = list[
    "capo_sagemaker.types.cfn_stack_update_parameter.CfnStackUpdateParameter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CfnStackUpdateParameters) -> list:
    import capo_sagemaker.types.cfn_stack_update_parameter

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.cfn_stack_update_parameter._serialize_aws_json_1_1(
                item
            )
        )
    return out
