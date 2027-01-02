"""Generated from Smithy shape ``com.amazonaws.sagemaker#TemplateProviderDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cfn_template_provider_detail


class TemplateProviderDetail(TypedDict, closed=True):
    cfn_template_provider_detail: NotRequired[
        "capo_sagemaker.types.cfn_template_provider_detail.CfnTemplateProviderDetail"
    ]
    """<p> Details about a CloudFormation template provider configuration and associated provisioning information. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TemplateProviderDetail:
    out: TemplateProviderDetail = {}  # type: ignore[typeddict-item]
    if data.get("CfnTemplateProviderDetail") is not None:
        import capo_sagemaker.types.cfn_template_provider_detail

        out["cfn_template_provider_detail"] = (
            capo_sagemaker.types.cfn_template_provider_detail._deserialize_aws_json_1_1(
                data["CfnTemplateProviderDetail"]
            )
        )
    return out
