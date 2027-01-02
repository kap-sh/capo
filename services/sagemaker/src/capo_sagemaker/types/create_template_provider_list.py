"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateTemplateProviderList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.create_template_provider

CreateTemplateProviderList: TypeAlias = list[
    "capo_sagemaker.types.create_template_provider.CreateTemplateProvider"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateTemplateProviderList) -> list:
    import capo_sagemaker.types.create_template_provider

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.create_template_provider._serialize_aws_json_1_1(item)
        )
    return out
