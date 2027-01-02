"""Generated from Smithy shape ``com.amazonaws.sagemaker#TemplateProviderDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.template_provider_detail

TemplateProviderDetailList: TypeAlias = list[
    "capo_sagemaker.types.template_provider_detail.TemplateProviderDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TemplateProviderDetailList:
    import capo_sagemaker.types.template_provider_detail

    out: TemplateProviderDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.template_provider_detail._deserialize_aws_json_1_1(
                item
            )
        )
    return out
