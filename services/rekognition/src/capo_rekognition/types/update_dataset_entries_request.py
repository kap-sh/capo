"""Generated from Smithy shape ``com.amazonaws.rekognition#UpdateDatasetEntriesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.dataset_arn
    import capo_rekognition.types.dataset_changes


class UpdateDatasetEntriesRequest(TypedDict, closed=True):
    dataset_arn: "capo_rekognition.types.dataset_arn.DatasetArn"
    """<p> The Amazon Resource Name (ARN) of the dataset that you want to update. </p>"""
    changes: "capo_rekognition.types.dataset_changes.DatasetChanges"
    """<p> The changes that you want to make to the dataset. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateDatasetEntriesRequest) -> dict:
    out: dict = {}
    out["DatasetArn"] = value["dataset_arn"]
    import capo_rekognition.types.dataset_changes

    out["Changes"] = capo_rekognition.types.dataset_changes._serialize_aws_json_1_1(
        value["changes"]
    )
    return out
