"""Generated from Smithy shape ``com.amazonaws.rekognition#MediaAnalysisJobDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.media_analysis_job_description

MediaAnalysisJobDescriptions: TypeAlias = list[
    "capo_rekognition.types.media_analysis_job_description.MediaAnalysisJobDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MediaAnalysisJobDescriptions:
    import capo_rekognition.types.media_analysis_job_description

    out: MediaAnalysisJobDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.media_analysis_job_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
