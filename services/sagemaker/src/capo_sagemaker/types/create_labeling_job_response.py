"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateLabelingJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.labeling_job_arn


class CreateLabelingJobResponse(TypedDict, closed=True):
    labeling_job_arn: NotRequired[
        "capo_sagemaker.types.labeling_job_arn.LabelingJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the labeling job. You use this ARN to identify the labeling job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateLabelingJobResponse:
    out: CreateLabelingJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("LabelingJobArn") is not None:
        out["labeling_job_arn"] = data["LabelingJobArn"]
    return out
