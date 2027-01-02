"""Generated from Smithy shape ``com.amazonaws.sagemaker#CodeRepositorySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.code_repository_summary

CodeRepositorySummaryList: TypeAlias = list[
    "capo_sagemaker.types.code_repository_summary.CodeRepositorySummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CodeRepositorySummaryList:
    import capo_sagemaker.types.code_repository_summary

    out: CodeRepositorySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.code_repository_summary._deserialize_aws_json_1_1(item)
        )
    return out
