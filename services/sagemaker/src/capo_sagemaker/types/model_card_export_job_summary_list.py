"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelCardExportJobSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.model_card_export_job_summary

ModelCardExportJobSummaryList: TypeAlias = list[
    "capo_sagemaker.types.model_card_export_job_summary.ModelCardExportJobSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ModelCardExportJobSummaryList:
    import capo_sagemaker.types.model_card_export_job_summary

    out: ModelCardExportJobSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.model_card_export_job_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
