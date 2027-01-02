"""Generated from Smithy shape ``com.amazonaws.rekognition#MediaAnalysisInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_rekognition.errors import DeserializationError

if TYPE_CHECKING:
    import capo_rekognition.types.s3_object


class MediaAnalysisInput(TypedDict, closed=True):
    s3_object: "capo_rekognition.types.s3_object.S3Object"


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MediaAnalysisInput) -> dict:
    out: dict = {}
    import capo_rekognition.types.s3_object

    out["S3Object"] = capo_rekognition.types.s3_object._serialize_aws_json_1_1(
        value["s3_object"]
    )
    return out


def _deserialize_aws_json_1_1(data: dict) -> MediaAnalysisInput:
    out: MediaAnalysisInput = {}  # type: ignore[typeddict-item]
    if data.get("S3Object") is not None:
        import capo_rekognition.types.s3_object

        out["s3_object"] = capo_rekognition.types.s3_object._deserialize_aws_json_1_1(
            data["S3Object"]
        )
    else:
        raise DeserializationError("MediaAnalysisInput.s3_object required")
    return out
