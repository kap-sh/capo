"""Generated from Smithy shape ``com.amazonaws.sagemaker#CfnStackParameter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cfn_stack_parameter_key
    import capo_sagemaker.types.cfn_stack_parameter_value


class CfnStackParameter(TypedDict, closed=True):
    key: NotRequired[
        "capo_sagemaker.types.cfn_stack_parameter_key.CfnStackParameterKey"
    ]
    """<p> The name of the CloudFormation parameter. </p>"""
    value: NotRequired[
        "capo_sagemaker.types.cfn_stack_parameter_value.CfnStackParameterValue"
    ]
    """<p> The value of the CloudFormation parameter. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CfnStackParameter:
    out: CfnStackParameter = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
