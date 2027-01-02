"""Generated from Smithy shape ``com.amazonaws.rekognition#Asset``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.ground_truth_manifest


class Asset(TypedDict, closed=True):
    ground_truth_manifest: NotRequired[
        "capo_rekognition.types.ground_truth_manifest.GroundTruthManifest"
    ]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Asset) -> dict:
    out: dict = {}
    if "ground_truth_manifest" in value:
        import capo_rekognition.types.ground_truth_manifest

        out["GroundTruthManifest"] = (
            capo_rekognition.types.ground_truth_manifest._serialize_aws_json_1_1(
                value["ground_truth_manifest"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> Asset:
    out: Asset = {}  # type: ignore[typeddict-item]
    if data.get("GroundTruthManifest") is not None:
        import capo_rekognition.types.ground_truth_manifest

        out["ground_truth_manifest"] = (
            capo_rekognition.types.ground_truth_manifest._deserialize_aws_json_1_1(
                data["GroundTruthManifest"]
            )
        )
    return out
