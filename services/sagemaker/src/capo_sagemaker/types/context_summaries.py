"""Generated from Smithy shape ``com.amazonaws.sagemaker#ContextSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.context_summary

ContextSummaries: TypeAlias = list[
    "capo_sagemaker.types.context_summary.ContextSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ContextSummaries:
    import capo_sagemaker.types.context_summary

    out: ContextSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.context_summary._deserialize_aws_json_1_1(item))
    return out
