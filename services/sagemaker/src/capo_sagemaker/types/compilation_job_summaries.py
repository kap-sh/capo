"""Generated from Smithy shape ``com.amazonaws.sagemaker#CompilationJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.compilation_job_summary

CompilationJobSummaries: TypeAlias = list[
    "capo_sagemaker.types.compilation_job_summary.CompilationJobSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CompilationJobSummaries:
    import capo_sagemaker.types.compilation_job_summary

    out: CompilationJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.compilation_job_summary._deserialize_aws_json_1_1(item)
        )
    return out
