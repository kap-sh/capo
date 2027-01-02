"""Generated from Smithy shape ``com.amazonaws.sagemaker#CfnTemplateProviderDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cfn_stack_detail
    import capo_sagemaker.types.cfn_stack_parameters
    import capo_sagemaker.types.cfn_template_name
    import capo_sagemaker.types.cfn_template_url
    import capo_sagemaker.types.role_arn


class CfnTemplateProviderDetail(TypedDict, closed=True):
    template_name: NotRequired["capo_sagemaker.types.cfn_template_name.CfnTemplateName"]
    """<p> The unique identifier of the template within the project. </p>"""
    template_url: NotRequired["capo_sagemaker.types.cfn_template_url.CfnTemplateURL"]
    """<p> The Amazon S3 URL of the CloudFormation template. </p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p> The IAM role used by CloudFormation to create the stack. </p>"""
    parameters: NotRequired[
        "capo_sagemaker.types.cfn_stack_parameters.CfnStackParameters"
    ]
    """<p> An array of CloudFormation stack parameters.</p>"""
    stack_detail: NotRequired["capo_sagemaker.types.cfn_stack_detail.CfnStackDetail"]
    """<p> Information about the CloudFormation stack created by the template provider. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CfnTemplateProviderDetail:
    out: CfnTemplateProviderDetail = {}  # type: ignore[typeddict-item]
    if data.get("TemplateName") is not None:
        out["template_name"] = data["TemplateName"]
    if data.get("TemplateURL") is not None:
        out["template_url"] = data["TemplateURL"]
    if data.get("RoleARN") is not None:
        out["role_arn"] = data["RoleARN"]
    if data.get("Parameters") is not None:
        import capo_sagemaker.types.cfn_stack_parameters

        out["parameters"] = (
            capo_sagemaker.types.cfn_stack_parameters._deserialize_aws_json_1_1(
                data["Parameters"]
            )
        )
    if data.get("StackDetail") is not None:
        import capo_sagemaker.types.cfn_stack_detail

        out["stack_detail"] = (
            capo_sagemaker.types.cfn_stack_detail._deserialize_aws_json_1_1(
                data["StackDetail"]
            )
        )
    return out
