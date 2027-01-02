"""Generated from Smithy shape ``com.amazonaws.rekognition#GroundTruthManifest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.s3_object


class GroundTruthManifest(TypedDict, closed=True):
    s3_object: NotRequired["capo_rekognition.types.s3_object.S3Object"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GroundTruthManifest) -> dict:
    out: dict = {}
    if "s3_object" in value:
        import capo_rekognition.types.s3_object

        out["S3Object"] = capo_rekognition.types.s3_object._serialize_aws_json_1_1(
            value["s3_object"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> GroundTruthManifest:
    out: GroundTruthManifest = {}  # type: ignore[typeddict-item]
    if data.get("S3Object") is not None:
        import capo_rekognition.types.s3_object

        out["s3_object"] = capo_rekognition.types.s3_object._deserialize_aws_json_1_1(
            data["S3Object"]
        )
    return out
