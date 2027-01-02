"""Generated from Smithy shape ``com.amazonaws.personalize#CreateDatasetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn


class CreateDatasetResponse(TypedDict, closed=True):
    dataset_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The ARN of the dataset.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateDatasetResponse:
    out: CreateDatasetResponse = {}  # type: ignore[typeddict-item]
    if data.get("datasetArn") is not None:
        out["dataset_arn"] = data["datasetArn"]
    return out
