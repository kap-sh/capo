"""Generated from Smithy shape ``com.amazonaws.rekognition#MediaAnalysisResults``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.media_analysis_model_versions
    import capo_rekognition.types.s3_object


class MediaAnalysisResults(TypedDict, closed=True):
    s3_object: NotRequired["capo_rekognition.types.s3_object.S3Object"]
    model_versions: NotRequired[
        "capo_rekognition.types.media_analysis_model_versions.MediaAnalysisModelVersions"
    ]
    """<p>Information about the model versions for the features selected in a given job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MediaAnalysisResults:
    out: MediaAnalysisResults = {}  # type: ignore[typeddict-item]
    if data.get("S3Object") is not None:
        import capo_rekognition.types.s3_object

        out["s3_object"] = capo_rekognition.types.s3_object._deserialize_aws_json_1_1(
            data["S3Object"]
        )
    if data.get("ModelVersions") is not None:
        import capo_rekognition.types.media_analysis_model_versions

        out["model_versions"] = (
            capo_rekognition.types.media_analysis_model_versions._deserialize_aws_json_1_1(
                data["ModelVersions"]
            )
        )
    return out
