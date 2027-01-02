"""Generated from Smithy shape ``com.amazonaws.rekognition#CreateDatasetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.dataset_arn


class CreateDatasetResponse(TypedDict, closed=True):
    dataset_arn: NotRequired["capo_rekognition.types.dataset_arn.DatasetArn"]
    """<p> The ARN of the created Amazon Rekognition Custom Labels dataset. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateDatasetResponse:
    out: CreateDatasetResponse = {}  # type: ignore[typeddict-item]
    if data.get("DatasetArn") is not None:
        out["dataset_arn"] = data["DatasetArn"]
    return out
