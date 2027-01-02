"""Generated from Smithy shape ``com.amazonaws.sagemaker#CfnUpdateTemplateProvider``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cfn_stack_update_parameters
    import capo_sagemaker.types.cfn_template_name
    import capo_sagemaker.types.cfn_template_url


class CfnUpdateTemplateProvider(TypedDict, closed=True):
    template_name: NotRequired["capo_sagemaker.types.cfn_template_name.CfnTemplateName"]
    """<p> The unique identifier of the template to update within the project. </p>"""
    template_url: NotRequired["capo_sagemaker.types.cfn_template_url.CfnTemplateURL"]
    """<p> The Amazon S3 URL of the CloudFormation template.</p>"""
    parameters: NotRequired[
        "capo_sagemaker.types.cfn_stack_update_parameters.CfnStackUpdateParameters"
    ]
    """<p> An array of CloudFormation stack parameters. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CfnUpdateTemplateProvider) -> dict:
    out: dict = {}
    if "template_name" in value:
        out["TemplateName"] = value["template_name"]
    if "template_url" in value:
        out["TemplateURL"] = value["template_url"]
    if "parameters" in value:
        import capo_sagemaker.types.cfn_stack_update_parameters

        out["Parameters"] = (
            capo_sagemaker.types.cfn_stack_update_parameters._serialize_aws_json_1_1(
                value["parameters"]
            )
        )
    return out
