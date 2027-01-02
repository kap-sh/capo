"""Generated from Smithy shape ``com.amazonaws.rekognition#MediaAnalysisManifestSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.s3_object


class MediaAnalysisManifestSummary(TypedDict, closed=True):
    s3_object: NotRequired["capo_rekognition.types.s3_object.S3Object"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MediaAnalysisManifestSummary:
    out: MediaAnalysisManifestSummary = {}  # type: ignore[typeddict-item]
    if data.get("S3Object") is not None:
        import capo_rekognition.types.s3_object

        out["s3_object"] = capo_rekognition.types.s3_object._deserialize_aws_json_1_1(
            data["S3Object"]
        )
    return out
