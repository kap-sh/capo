"""Generated from Smithy shape ``com.amazonaws.sagemaker#ArtifactSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.artifact_summary

ArtifactSummaries: TypeAlias = list[
    "capo_sagemaker.types.artifact_summary.ArtifactSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ArtifactSummaries:
    import capo_sagemaker.types.artifact_summary

    out: ArtifactSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.artifact_summary._deserialize_aws_json_1_1(item)
        )
    return out
