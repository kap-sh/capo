"""Generated from Smithy shape ``com.amazonaws.rekognition#DatasetSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.dataset_arn
    import capo_rekognition.types.ground_truth_manifest


class DatasetSource(TypedDict, closed=True):
    ground_truth_manifest: NotRequired[
        "capo_rekognition.types.ground_truth_manifest.GroundTruthManifest"
    ]
    dataset_arn: NotRequired["capo_rekognition.types.dataset_arn.DatasetArn"]
    """<p> The ARN of an Amazon Rekognition Custom Labels dataset that you want to copy. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DatasetSource) -> dict:
    out: dict = {}
    if "ground_truth_manifest" in value:
        import capo_rekognition.types.ground_truth_manifest

        out["GroundTruthManifest"] = (
            capo_rekognition.types.ground_truth_manifest._serialize_aws_json_1_1(
                value["ground_truth_manifest"]
            )
        )
    if "dataset_arn" in value:
        out["DatasetArn"] = value["dataset_arn"]
    return out
