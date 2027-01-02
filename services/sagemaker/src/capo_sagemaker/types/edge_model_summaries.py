"""Generated from Smithy shape ``com.amazonaws.sagemaker#EdgeModelSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.edge_model_summary

EdgeModelSummaries: TypeAlias = list[
    "capo_sagemaker.types.edge_model_summary.EdgeModelSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EdgeModelSummaries:
    import capo_sagemaker.types.edge_model_summary

    out: EdgeModelSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.edge_model_summary._deserialize_aws_json_1_1(item)
        )
    return out
