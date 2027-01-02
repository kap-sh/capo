"""Generated from Smithy shape ``com.amazonaws.bedrock#CustomModelDeploymentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.custom_model_deployment_summary

CustomModelDeploymentSummaryList: TypeAlias = list[
    "capo_bedrock.types.custom_model_deployment_summary.CustomModelDeploymentSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CustomModelDeploymentSummaryList:
    import capo_bedrock.types.custom_model_deployment_summary

    out: CustomModelDeploymentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock.types.custom_model_deployment_summary._deserialize_json(item)
        )
    return out
