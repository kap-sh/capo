"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#CancelTrainedModelInferenceJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanroomsml.types.trained_model_inference_job_arn
    import capo_cleanroomsml.types.uuid


class CancelTrainedModelInferenceJobRequest(TypedDict, closed=True):
    membership_identifier: "capo_cleanroomsml.types.uuid.UUID"
    """<p>The membership ID of the trained model inference job that you want to cancel.</p>"""
    trained_model_inference_job_arn: "capo_cleanroomsml.types.trained_model_inference_job_arn.TrainedModelInferenceJobArn"
    """<p>The Amazon Resource Name (ARN) of the trained model inference job that you want to cancel.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CancelTrainedModelInferenceJobRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> CancelTrainedModelInferenceJobRequest:
    out: CancelTrainedModelInferenceJobRequest = {}  # type: ignore[typeddict-item]
    if data.get("membershipIdentifier") is not None:
        out["membership_identifier"] = data["membershipIdentifier"]
    else:
        out["membership_identifier"] = ""
    if data.get("trainedModelInferenceJobArn") is not None:
        out["trained_model_inference_job_arn"] = data["trainedModelInferenceJobArn"]
    else:
        out["trained_model_inference_job_arn"] = ""
    return out
