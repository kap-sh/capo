"""Generated from Smithy shape ``com.amazonaws.sagemaker#LabelingJobOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_arn
    import capo_sagemaker.types.s3_uri


class LabelingJobOutput(TypedDict, closed=True):
    output_dataset_s3_uri: NotRequired["capo_sagemaker.types.s3_uri.S3Uri"]
    """<p>The Amazon S3 bucket location of the manifest file for labeled data. </p>"""
    final_active_learning_model_arn: NotRequired[
        "capo_sagemaker.types.model_arn.ModelArn"
    ]
    """<p>The Amazon Resource Name (ARN) for the most recent SageMaker model trained as part of automated data labeling. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LabelingJobOutput:
    out: LabelingJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("OutputDatasetS3Uri") is not None:
        out["output_dataset_s3_uri"] = data["OutputDatasetS3Uri"]
    if data.get("FinalActiveLearningModelArn") is not None:
        out["final_active_learning_model_arn"] = data["FinalActiveLearningModelArn"]
    return out
