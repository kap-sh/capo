"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrainingProgressInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.total_step_count_per_epoch
    import capo_sagemaker.types.training_epoch_count
    import capo_sagemaker.types.training_epoch_index
    import capo_sagemaker.types.training_step_index


class TrainingProgressInfo(TypedDict, closed=True):
    total_step_count_per_epoch: NotRequired[
        "capo_sagemaker.types.total_step_count_per_epoch.TotalStepCountPerEpoch"
    ]
    """<p> The total step count per epoch. </p>"""
    current_step: NotRequired[
        "capo_sagemaker.types.training_step_index.TrainingStepIndex"
    ]
    """<p> The current step number. </p>"""
    current_epoch: NotRequired[
        "capo_sagemaker.types.training_epoch_index.TrainingEpochIndex"
    ]
    """<p> The current epoch number. </p>"""
    max_epoch: NotRequired[
        "capo_sagemaker.types.training_epoch_count.TrainingEpochCount"
    ]
    """<p> The maximum number of epochs for this job. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TrainingProgressInfo:
    out: TrainingProgressInfo = {}  # type: ignore[typeddict-item]
    if data.get("TotalStepCountPerEpoch") is not None:
        out["total_step_count_per_epoch"] = data["TotalStepCountPerEpoch"]
    if data.get("CurrentStep") is not None:
        out["current_step"] = data["CurrentStep"]
    if data.get("CurrentEpoch") is not None:
        out["current_epoch"] = data["CurrentEpoch"]
    if data.get("MaxEpoch") is not None:
        out["max_epoch"] = data["MaxEpoch"]
    return out
