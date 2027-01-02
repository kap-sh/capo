"""Generated from Smithy shape ``com.amazonaws.sagemaker#MlflowAppSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.mlflow_app_summary

MlflowAppSummaries: TypeAlias = list[
    "capo_sagemaker.types.mlflow_app_summary.MlflowAppSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MlflowAppSummaries:
    import capo_sagemaker.types.mlflow_app_summary

    out: MlflowAppSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.mlflow_app_summary._deserialize_aws_json_1_1(item)
        )
    return out
