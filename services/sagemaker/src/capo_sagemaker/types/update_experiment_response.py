"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateExperimentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.experiment_arn


class UpdateExperimentResponse(TypedDict, closed=True):
    experiment_arn: NotRequired["capo_sagemaker.types.experiment_arn.ExperimentArn"]
    """<p>The Amazon Resource Name (ARN) of the experiment.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateExperimentResponse:
    out: UpdateExperimentResponse = {}  # type: ignore[typeddict-item]
    if data.get("ExperimentArn") is not None:
        out["experiment_arn"] = data["ExperimentArn"]
    return out
