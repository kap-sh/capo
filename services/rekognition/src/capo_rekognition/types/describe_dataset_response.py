"""Generated from Smithy shape ``com.amazonaws.rekognition#DescribeDatasetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.dataset_description


class DescribeDatasetResponse(TypedDict, closed=True):
    dataset_description: NotRequired[
        "capo_rekognition.types.dataset_description.DatasetDescription"
    ]
    """<p> The description for the dataset. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDatasetResponse:
    out: DescribeDatasetResponse = {}  # type: ignore[typeddict-item]
    if data.get("DatasetDescription") is not None:
        import capo_rekognition.types.dataset_description

        out["dataset_description"] = (
            capo_rekognition.types.dataset_description._deserialize_aws_json_1_1(
                data["DatasetDescription"]
            )
        )
    return out
